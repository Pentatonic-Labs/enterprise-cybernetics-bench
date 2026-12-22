#!/usr/bin/env python3
"""Surgical MXFP8-over-NVFP4 LoRA + Optional BF16 MTP Checkpoint Patcher.

Merges dense/attention/shared-expert PEFT LoRA adapters directly onto a frozen
hybrid NVFP4 + MXFP8 MoE checkpoint (e.g. Qwen4-35B-A3B NVFP4) in ~30 seconds
on CPU while leaving 100% of NVFP4 routed experts, vision tensors, routers,
norms, and embeddings bit-identical:

  1. Asserts 0 overlap between LoRA target modules and NVFP4 tensors (`*_scale_2`).
  2. Verifies bit-exact MXFP8 (block-32 E8M0 + float8_e4m3fn) reproduction on
     untouched base BF16 linears before touching any shard.
  3. Merges W' = bf16(W_f32 + (lora_alpha / r) * (B @ A)) into targeted BF16
     linears and re-quantizes ONLY those linears (2 tensors each: weight + scale).
  4. Optionally patches pure-BF16 non-expert MTP speculative drafter tensors
     (e.g. 29 tensors in shard 5), keeping NVFP4 MTP routed experts untouched.
  5. Hardlinks untouched shards & metadata files and verifies 0 key/shape/dtype
     mismatches across every tensor in the exported checkpoint.

Usage:
    # CPU self-test (zero model weights required):
    CUDA_VISIBLE_DEVICES="" python3 tools/surgical_mxfp8_over_nvfp4.py --self-test

    # Real surgical export:
    CUDA_VISIBLE_DEVICES="" python3 tools/surgical_mxfp8_over_nvfp4.py \\
        --src-nvfp4 /path/to/Qwen4-35B-A3B-NVFP4 \\
        --src-bf16 /path/to/Qwen4-35B-A3B \\
        --adapter-dir /path/to/peft_lora_adapter \\
        --mtp-bf16 /path/to/mtp_bf16_weights.safetensors \\
        --dst /path/to/output_nvfp4_checkpoint
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import tempfile
import time
from typing import Any, Callable, Dict, List, Optional, Tuple

import torch
from safetensors import safe_open
from safetensors.torch import load_file, save_file

MXFP8_BLOCK_SIZE = 32
MXFP8_E4M3_MAX = 448.0


def mxfp8_quantize_reference(w_bf16: torch.Tensor) -> Tuple[torch.Tensor, torch.Tensor]:
    """Pure-PyTorch block-32 MXFP8 quantizer (uint8 E8M0 scale + float8_e4m3fn)."""
    if w_bf16.ndim != 2 or w_bf16.shape[-1] % MXFP8_BLOCK_SIZE != 0:
        raise ValueError(f"Expected 2D weight with cols % {MXFP8_BLOCK_SIZE} == 0, got {tuple(w_bf16.shape)}")
    rows, cols = w_bf16.shape
    w_f32 = w_bf16.float().view(rows, cols // MXFP8_BLOCK_SIZE, MXFP8_BLOCK_SIZE)
    amax = w_f32.abs().amax(dim=-1)
    ratio = (amax / MXFP8_E4M3_MAX).clamp(min=2.0 ** -126)
    exp = torch.ceil(torch.log2(ratio)).clamp(-127.0, 127.0)
    exp = torch.where(amax == 0.0, torch.full_like(exp, -127.0), exp)
    scale_u8 = (exp + 127.0).to(torch.uint8)
    scale_f32 = torch.pow(2.0, scale_u8.float() - 127.0).unsqueeze(-1)
    q_fp8 = (w_f32 / scale_f32).clamp(-MXFP8_E4M3_MAX, MXFP8_E4M3_MAX).to(torch.float8_e4m3fn)
    return q_fp8.view(rows, cols).contiguous(), scale_u8.contiguous()


def mxfp8_dequantize_reference(q_fp8: torch.Tensor, scale_u8: torch.Tensor) -> torch.Tensor:
    """Dequantize block-32 MXFP8 weight + uint8 E8M0 scale to float32."""
    rows, cols = q_fp8.shape
    scale_f32 = torch.pow(2.0, scale_u8.float() - 127.0).unsqueeze(-1)
    return (q_fp8.float().view(rows, cols // MXFP8_BLOCK_SIZE, MXFP8_BLOCK_SIZE) * scale_f32).view(rows, cols)


def _resolve_quantizer(backend: str) -> Tuple[str, Callable[[torch.Tensor], Tuple[torch.Tensor, torch.Tensor]]]:
    if backend in ("auto", "modelopt"):
        try:
            from modelopt.torch.quantization.qtensor import MXFP8QTensor

            def _modelopt_q(w: torch.Tensor) -> Tuple[torch.Tensor, torch.Tensor]:
                q_obj, sc = MXFP8QTensor.quantize(w)
                return q_obj._quantized_data.contiguous(), sc.contiguous()

            return "modelopt", _modelopt_q
        except ImportError:
            if backend == "modelopt":
                raise
    return "reference", mxfp8_quantize_reference


def _map_lora_to_checkpoint_key(mod_name: str, weight_map: Dict[str, str]) -> str:
    direct = f"{mod_name}.weight"
    if direct in weight_map:
        return direct
    if mod_name.startswith("model.layers."):
        nested = "model.language_model." + mod_name[len("model."):] + ".weight"
        if nested in weight_map:
            return nested
    raise KeyError(f"Could not map LoRA module {mod_name!r} to checkpoint weight_map")


def surgical_patch_mxfp8_over_nvfp4(
    *,
    src_nvfp4: str,
    src_bf16: str,
    adapter_dir: str,
    dst_dir: str,
    mtp_bf16_path: Optional[str] = None,
    backend: str = "auto",
    sanity_check_count: int = 3,
) -> Dict[str, Any]:
    """Surgically merge PEFT LoRA + optional BF16 MTP weights onto an NVFP4/MXFP8 checkpoint."""
    t0 = time.perf_counter()
    backend_used, quantize_fn = _resolve_quantizer(backend)

    src_q_p = Path(src_nvfp4)
    src_bf_p = Path(src_bf16)
    adp_p = Path(adapter_dir)
    dst_p = Path(dst_dir)
    if dst_p.exists():
        shutil.rmtree(dst_p)
    dst_p.mkdir(parents=True, exist_ok=True)

    adp_cfg = json.loads((adp_p / "adapter_config.json").read_text(encoding="utf-8"))
    lora_scale = float(adp_cfg["lora_alpha"]) / float(adp_cfg["r"])
    adp_sd = load_file(str(adp_p / "adapter_model.safetensors"))

    wm_q: Dict[str, str] = json.loads((src_q_p / "model.safetensors.index.json").read_text(encoding="utf-8"))["weight_map"]
    wm_bf: Dict[str, str] = json.loads((src_bf_p / "model.safetensors.index.json").read_text(encoding="utf-8"))["weight_map"]

    mod_names = sorted({
        k[len("base_model.model.") : -len(".lora_A.weight")]
        for k in adp_sd
        if k.startswith("base_model.model.") and k.endswith(".lora_A.weight")
    })
    if not mod_names:
        raise ValueError(f"No PEFT LoRA modules found in {adp_p / 'adapter_model.safetensors'}")

    # 1. Fail-closed NVFP4 zero-overlap check (`*_scale_2` identifies NVFP4 dual-scaled tensors)
    mapped_pairs: List[Tuple[str, str, str]] = []
    nvfp4_overlap = 0
    for mn in mod_names:
        qk = _map_lora_to_checkpoint_key(mn, wm_q)
        bk = _map_lora_to_checkpoint_key(mn, wm_bf)
        if (qk + "_scale_2") in wm_q:
            nvfp4_overlap += 1
        if (qk + "_scale") not in wm_q:
            raise ValueError(f"Target {qk!r} has no MXFP8 scale tensor ({qk}_scale)")
        mapped_pairs.append((mn, qk, bk))
    if nvfp4_overlap > 0:
        raise ValueError(f"Refusing export: {nvfp4_overlap} LoRA module(s) overlap frozen NVFP4 tensors!")

    bf_open: Dict[str, Any] = {}
    q_open: Dict[str, Any] = {}

    def _read_bf(k: str) -> torch.Tensor:
        sh = wm_bf[k]
        if sh not in bf_open:
            bf_open[sh] = safe_open(str(src_bf_p / sh), framework="pt")
        return bf_open[sh].get_tensor(k)

    def _read_q(k: str) -> torch.Tensor:
        sh = wm_q[k]
        if sh not in q_open:
            q_open[sh] = safe_open(str(src_q_p / sh), framework="pt")
        return q_open[sh].get_tensor(k)

    # 2. Bit-exact MXFP8 round-trip check on untouched base BF16 linears
    n_check = min(int(sanity_check_count), len(mapped_pairs))
    for _, qk, bk in mapped_pairs[:n_check]:
        q_chk, sc_chk = quantize_fn(_read_bf(bk))
        if not torch.equal(q_chk.view(torch.uint8), _read_q(qk).view(torch.uint8)):
            raise RuntimeError(f"Bit-exact MXFP8 weight check failed on untouched linear {qk}")
        if not torch.equal(sc_chk, _read_q(qk + "_scale")):
            raise RuntimeError(f"Bit-exact MXFP8 scale check failed on untouched linear {qk}_scale")

    # 3. Merge LoRA into targeted BF16 linears and re-quantize strictly those linears
    patches_by_shard: Dict[str, Dict[str, torch.Tensor]] = {}
    max_rel_delta = 0.0
    max_deq_err = 0.0
    for mn, qk, bk in mapped_pairs:
        w_bf = _read_bf(bk).float()
        a_mat = adp_sd[f"base_model.model.{mn}.lora_A.weight"].float()
        b_mat = adp_sd[f"base_model.model.{mn}.lora_B.weight"].float()
        delta = (b_mat @ a_mat) * lora_scale
        max_rel_delta = max(max_rel_delta, float(delta.norm().item() / max(w_bf.norm().item(), 1e-8)))

        w_merged = (w_bf + delta).to(torch.bfloat16)
        q_fp8, sc_u8 = quantize_fn(w_merged)
        w_deq = mxfp8_dequantize_reference(q_fp8, sc_u8)
        deq_err = float((w_deq - w_merged.float()).norm().item() / max(w_merged.float().norm().item(), 1e-8))
        max_deq_err = max(max_deq_err, deq_err)

        patches_by_shard.setdefault(wm_q[qk], {})[qk] = q_fp8
        patches_by_shard.setdefault(wm_q[qk + "_scale"], {})[qk + "_scale"] = sc_u8

    # 4. Optional pure-BF16 non-expert MTP drafter patch
    mtp_patched_count = 0
    mtp_max_rel_delta = 0.0
    if mtp_bf16_path is not None:
        mtp_sd = load_file(str(mtp_bf16_path))
        for k, v in mtp_sd.items():
            if not k.startswith("mtp.") or ".mlp.experts." in k:
                raise ValueError(f"Refusing non-BF16 or expert MTP key: {k}")
            if k not in wm_q:
                raise KeyError(f"MTP key missing from destination index: {k}")
            orig = _read_q(k)
            if orig.shape != v.shape or orig.dtype != v.dtype:
                raise ValueError(f"MTP shape/dtype mismatch on {k}: {orig.shape}/{orig.dtype} vs {v.shape}/{v.dtype}")
            rel_d = float((v.float() - orig.float()).norm().item() / max(orig.float().norm().item(), 1e-8))
            mtp_max_rel_delta = max(mtp_max_rel_delta, rel_d)
            patches_by_shard.setdefault(wm_q[k], {})[k] = v.to(torch.bfloat16).contiguous()
            mtp_patched_count += 1

    bf_open.clear()
    q_open.clear()

    # 5. Hardlink metadata & untouched shards; rewrite only patched shards
    for item in src_q_p.iterdir():
        if item.name.endswith(".safetensors"):
            continue
        dst_item = dst_p / item.name
        if item.is_dir():
            shutil.copytree(item, dst_item)
        else:
            try:
                os.link(item, dst_item)
            except OSError:
                shutil.copy2(item, dst_item)

    all_shards = sorted(set(wm_q.values()))
    touched_shards: List[str] = []
    untouched_shards: List[str] = []
    total_patched = 0
    for sh in all_shards:
        src_sh = src_q_p / sh
        dst_sh = dst_p / sh
        if sh not in patches_by_shard:
            try:
                os.link(src_sh, dst_sh)
            except OSError:
                shutil.copy2(src_sh, dst_sh)
            untouched_shards.append(sh)
        else:
            sd_sh = load_file(str(src_sh))
            for k, v in patches_by_shard[sh].items():
                if k not in sd_sh or sd_sh[k].shape != v.shape or sd_sh[k].dtype != v.dtype:
                    raise RuntimeError(f"Shard integrity mismatch on {k}")
                sd_sh[k] = v
                total_patched += 1
            save_file(sd_sh, str(dst_sh))
            del sd_sh
            touched_shards.append(sh)

    # 6. Verify 0 key/shape/dtype diffs across all shards
    verified_keys = 0
    for sh in all_shards:
        with safe_open(str(dst_p / sh), framework="pt") as f_dst, safe_open(str(src_q_p / sh), framework="pt") as f_src:
            k_dst = sorted(f_dst.keys())
            k_src = sorted(f_src.keys())
            if k_dst != k_src:
                raise RuntimeError(f"Key mismatch in {sh}")
            for k in k_dst:
                s_dst = f_dst.get_slice(k)
                s_src = f_src.get_slice(k)
                if s_dst.get_shape() != s_src.get_shape() or s_dst.get_dtype() != s_src.get_dtype():
                    raise RuntimeError(f"Tensor metadata mismatch on {k}")
                verified_keys += 1
    if verified_keys != len(wm_q):
        raise RuntimeError(f"Verified {verified_keys} tensors != index count {len(wm_q)}")

    manifest = {
        "backend": backend_used,
        "lora_modules_merged": len(mapped_pairs),
        "nvfp4_overlap_count": nvfp4_overlap,
        "sanity_bit_exact_checked": n_check,
        "main_mxfp8_patched_tensors": len(mapped_pairs) * 2,
        "mtp_bf16_patched_tensors": mtp_patched_count,
        "patched_tensors_total": total_patched,
        "frozen_tensors_bit_identical": len(wm_q) - total_patched,
        "total_tensors": len(wm_q),
        "schema_mismatches": 0,
        "touched_shards": touched_shards,
        "untouched_shards": untouched_shards,
        "max_main_relative_weight_delta": round(max_rel_delta, 6),
        "max_mxfp8_dequant_rel_err": round(max_deq_err, 6),
        "max_mtp_relative_weight_delta": round(mtp_max_rel_delta, 6),
        "elapsed_s": round(time.perf_counter() - t0, 3),
    }
    (dst_p / "surgical_export_manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    return manifest


def run_self_test() -> Dict[str, Any]:
    """CPU-only self-test synthesizing a mock hybrid NVFP4+MXFP8+MTP checkpoint."""
    torch.manual_seed(70)
    with tempfile.TemporaryDirectory() as td:
        root = Path(td)
        src_bf = root / "bf16"
        src_q = root / "nvfp4"
        adp = root / "adapter"
        dst = root / "out_nvfp4"
        for p in (src_bf, src_q, adp):
            p.mkdir(parents=True)

        # Build 4 MXFP8 dense linears (shard 1), 2 frozen NVFP4 routed experts (shard 2),
        # and 2 BF16 MTP tensors (shard 3)
        sh1_bf, sh1_q = {}, {}
        adp_sd = {}
        for i in range(4):
            mod = f"model.layers.{i}.self_attn.q_proj"
            qk = f"model.language_model.layers.{i}.self_attn.q_proj.weight"
            w = torch.randn(64, 128, dtype=torch.bfloat16) * 0.05
            q_fp8, sc_u8 = mxfp8_quantize_reference(w)
            sh1_bf[qk] = w
            sh1_q[qk] = q_fp8
            sh1_q[qk + "_scale"] = sc_u8
            adp_sd[f"base_model.model.{mod}.lora_A.weight"] = torch.randn(4, 128, dtype=torch.bfloat16) * 0.02
            adp_sd[f"base_model.model.{mod}.lora_B.weight"] = torch.randn(64, 4, dtype=torch.bfloat16) * 0.02

        # Frozen NVFP4 routed experts in untouched shard 2
        sh2_q = {}
        for e in range(2):
            ek = f"model.language_model.layers.0.mlp.experts.{e}.gate_proj.weight"
            sh2_q[ek] = torch.randint(0, 255, (64, 64), dtype=torch.uint8)
            sh2_q[ek + "_scale"] = torch.randint(0, 255, (64, 4), dtype=torch.uint8)
            sh2_q[ek + "_scale_2"] = torch.tensor(0.01, dtype=torch.float32)

        # Pure-BF16 MTP tensors + frozen NVFP4 MTP expert in shard 3
        sh3_q = {
            "mtp.fc_hidden.weight": torch.randn(64, 64, dtype=torch.bfloat16) * 0.05,
            "mtp.layers.0.self_attn.o_proj.weight": torch.randn(64, 64, dtype=torch.bfloat16) * 0.05,
            "mtp.layers.0.mlp.experts.0.down_proj.weight": torch.randint(0, 255, (64, 64), dtype=torch.uint8),
            "mtp.layers.0.mlp.experts.0.down_proj.weight_scale": torch.randint(0, 255, (64, 4), dtype=torch.uint8),
            "mtp.layers.0.mlp.experts.0.down_proj.weight_scale_2": torch.tensor(0.02, dtype=torch.float32),
        }
        mtp_patch = {
            "mtp.fc_hidden.weight": sh3_q["mtp.fc_hidden.weight"] + 0.005,
            "mtp.layers.0.self_attn.o_proj.weight": sh3_q["mtp.layers.0.self_attn.o_proj.weight"] - 0.005,
        }

        save_file(sh1_bf, str(src_bf / "model-00001-of-00001.safetensors"))
        (src_bf / "model.safetensors.index.json").write_text(
            json.dumps({"weight_map": {k: "model-00001-of-00001.safetensors" for k in sh1_bf}}), encoding="utf-8"
        )

        save_file(sh1_q, str(src_q / "model-00001-of-00003.safetensors"))
        save_file(sh2_q, str(src_q / "model-00002-of-00003.safetensors"))
        save_file(sh3_q, str(src_q / "model-00003-of-00003.safetensors"))
        wm_q = {}
        for sh_name, sd in [
            ("model-00001-of-00003.safetensors", sh1_q),
            ("model-00002-of-00003.safetensors", sh2_q),
            ("model-00003-of-00003.safetensors", sh3_q),
        ]:
            for k in sd:
                wm_q[k] = sh_name
        (src_q / "model.safetensors.index.json").write_text(json.dumps({"weight_map": wm_q}), encoding="utf-8")
        (src_q / "config.json").write_text(json.dumps({"model_type": "mock_nvfp4_moe"}), encoding="utf-8")

        save_file(adp_sd, str(adp / "adapter_model.safetensors"))
        (adp / "adapter_config.json").write_text(json.dumps({"r": 4, "lora_alpha": 8}), encoding="utf-8")
        mtp_path = root / "mtp_bf16.safetensors"
        save_file(mtp_patch, str(mtp_path))

        manifest = surgical_patch_mxfp8_over_nvfp4(
            src_nvfp4=str(src_q),
            src_bf16=str(src_bf),
            adapter_dir=str(adp),
            dst_dir=str(dst),
            mtp_bf16_path=str(mtp_path),
            backend="reference",
        )

        def _require(cond: bool, msg: str) -> None:
            if not cond:
                raise RuntimeError(f"Self-test verification failed: {msg}")

        _require(manifest["nvfp4_overlap_count"] == 0, f"nvfp4_overlap_count={manifest['nvfp4_overlap_count']}")
        _require(manifest["main_mxfp8_patched_tensors"] == 8, f"main_mxfp8_patched_tensors={manifest['main_mxfp8_patched_tensors']}")
        _require(manifest["mtp_bf16_patched_tensors"] == 2, f"mtp_bf16_patched_tensors={manifest['mtp_bf16_patched_tensors']}")
        _require(manifest["frozen_tensors_bit_identical"] == 9, f"frozen_tensors_bit_identical={manifest['frozen_tensors_bit_identical']}")
        _require(manifest["untouched_shards"] == ["model-00002-of-00003.safetensors"], f"untouched_shards={manifest['untouched_shards']}")
        _require(manifest["schema_mismatches"] == 0, f"schema_mismatches={manifest['schema_mismatches']}")

        # Verify frozen NVFP4 routed experts are 100% bit-identical (tensor equality + shard SHA-256)
        src_sh2_path = src_q / "model-00002-of-00003.safetensors"
        dst_sh2_path = dst / "model-00002-of-00003.safetensors"
        src_sh2_sha = hashlib.sha256(src_sh2_path.read_bytes()).hexdigest()
        dst_sh2_sha = hashlib.sha256(dst_sh2_path.read_bytes()).hexdigest()
        _require(src_sh2_sha == dst_sh2_sha, f"Frozen shard SHA-256 mismatch: {src_sh2_sha} != {dst_sh2_sha}")
        dst_sh2 = load_file(str(dst_sh2_path))
        for k, v in sh2_q.items():
            _require(bool(torch.equal(dst_sh2[k], v)), f"Frozen NVFP4 tensor modified: {k}")

        # Verify fail-closed guard rejects any LoRA touching an NVFP4 expert
        bad_adp = root / "bad_adapter"
        bad_adp.mkdir()
        bad_sd = {
            "base_model.model.model.layers.0.mlp.experts.0.gate_proj.lora_A.weight": torch.zeros(4, 64),
            "base_model.model.model.layers.0.mlp.experts.0.gate_proj.lora_B.weight": torch.zeros(64, 4),
        }
        save_file(bad_sd, str(bad_adp / "adapter_model.safetensors"))
        (bad_adp / "adapter_config.json").write_text(json.dumps({"r": 4, "lora_alpha": 8}), encoding="utf-8")
        sh1_bf["model.language_model.layers.0.mlp.experts.0.gate_proj.weight"] = torch.zeros(64, 64, dtype=torch.bfloat16)
        save_file(sh1_bf, str(src_bf / "model-00001-of-00001.safetensors"))
        (src_bf / "model.safetensors.index.json").write_text(
            json.dumps({"weight_map": {k: "model-00001-of-00001.safetensors" for k in sh1_bf}}), encoding="utf-8"
        )
        overlap_blocked = False
        try:
            surgical_patch_mxfp8_over_nvfp4(
                src_nvfp4=str(src_q), src_bf16=str(src_bf), adapter_dir=str(bad_adp), dst_dir=str(root / "bad_out"), backend="reference"
            )
        except ValueError:
            overlap_blocked = True
        _require(overlap_blocked, "Fail-closed NVFP4 overlap guard did not trigger!")

        out = {
            "self_test": "PASS",
            "nvfp4_overlap_guard": "BLOCKED_AS_EXPECTED",
            "frozen_shard_sha256_verified": True,
            "manifest": manifest,
        }
        print(json.dumps(out, indent=2))
        return out


def main() -> int:
    ap = argparse.ArgumentParser(description="Surgical MXFP8-over-NVFP4 LoRA + optional BF16 MTP export utility")
    ap.add_argument("--self-test", action="store_true", help="Run CPU self-test without model weights.")
    ap.add_argument("--src-nvfp4", default="", help="Base hybrid NVFP4/MXFP8 checkpoint directory.")
    ap.add_argument("--src-bf16", default="", help="Matching base BF16 checkpoint directory.")
    ap.add_argument("--adapter-dir", default="", help="PEFT LoRA adapter directory.")
    ap.add_argument("--mtp-bf16", default="", help="Optional safetensors file of pure-BF16 MTP weights.")
    ap.add_argument("--dst", default="", help="Destination directory for patched NVFP4 checkpoint.")
    ap.add_argument("--backend", choices=["auto", "modelopt", "reference"], default="auto")
    args = ap.parse_args()

    if args.self_test:
        run_self_test()
        return 0

    for req in ("src_nvfp4", "src_bf16", "adapter_dir", "dst"):
        if not getattr(args, req):
            ap.error(f"--{req.replace('_', '-')} is required unless --self-test is set")

    manifest = surgical_patch_mxfp8_over_nvfp4(
        src_nvfp4=args.src_nvfp4,
        src_bf16=args.src_bf16,
        adapter_dir=args.adapter_dir,
        dst_dir=args.dst,
        mtp_bf16_path=args.mtp_bf16 or None,
        backend=args.backend,
    )
    print(json.dumps(manifest, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
