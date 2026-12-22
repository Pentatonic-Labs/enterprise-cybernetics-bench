# Surgical MXFP8-over-NVFP4 Checkpoint Update Utility

[`surgical_mxfp8_over_nvfp4.py`](surgical_mxfp8_over_nvfp4.py) updates a hybrid Blackwell `NVFP4 + MXFP8` MoE checkpoint (such as [PentatonicLabs/Qwen4-35B-A3B-NVFP4](https://huggingface.co/PentatonicLabs/Qwen4-35B-A3B-NVFP4)) with a PEFT LoRA adapter and optional co-adapted `BF16` MTP speculative drafter weights in **~30 seconds on CPU**, without re-quantizing the routed experts.

## Why it works

In hybrid `NVFP4 + MXFP8` MoE exports:

- The routed MoE experts (`256 x 40` in `Qwen4-35B-A3B`) are stored in dual-scaled `NVFP4` (`weight`, `weight_scale`, `weight_scale_2`).
- The dense, attention, and shared-expert linears (`250` modules, `500` tensors) are stored in block-32 `MXFP8` (`float8_e4m3fn` + `uint8` E8M0 `weight_scale`).
- The `29` non-expert Multi-Token Prediction (MTP) drafter tensors are stored in pure `BF16`.

When post-training adapters target only dense/attention/shared-expert linears, there is **zero overlap** with any `NVFP4` routed expert. Merging into the matching `BF16` source linears and re-quantizing strictly those `500` `MXFP8` tensors (plus optional `29` `BF16` MTP tensors) leaves **`95,768 / 96,297` frozen tensors bit-identical** and completes in `29.5 s` on CPU.

## Safety checks enforced in code

1. **Zero-overlap assertion:** Refuses export if any LoRA module maps to a tensor with a `*_scale_2` NVFP4 secondary scale.
2. **Bit-exact round-trip verification:** Re-quantizes untouched base `BF16` linears first and asserts `0` bit differences against the existing `MXFP8` checkpoint (`weight` and `weight_scale`).
3. **Header-level schema audit:** Verifies every shard's key set, shapes, and dtypes match the base checkpoint (`0` schema mismatches).

## Usage

Run the CPU-only self-test (no model weights or GPU required):

```bash
CUDA_VISIBLE_DEVICES="" python3 tools/surgical_mxfp8_over_nvfp4.py --self-test
```

Run a real export (requires `torch`, `safetensors`, and `nvidia-modelopt` for `--backend modelopt`):

```bash
CUDA_VISIBLE_DEVICES="" python3 tools/surgical_mxfp8_over_nvfp4.py \
    --src-nvfp4 /path/to/Qwen4-35B-A3B-NVFP4 \
    --src-bf16 /path/to/Qwen4-35B-A3B \
    --adapter-dir /path/to/peft_lora_adapter \
    --mtp-bf16 /path/to/mtp_bf16_weights.safetensors \
    --dst /path/to/output_nvfp4_checkpoint
```
