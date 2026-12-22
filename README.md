# Enterprise Cybernetics Benchmark

![The Business World Model — Hierarchical Cybernetics Engine](assets/business-world-model-poster.jpg)

Independent verification benchmark, deterministic verifier, full 9-page technical research paper, executive report, and 30-second Blackwell `MXFP8`-over-`NVFP4` surgical update utility for **Hierarchical Cybernetics in Enterprise Operations** — the closed-loop research program behind Pentatonic's private Seesa platform.

> **[Read the Technical Paper (PDF)](paper/business_world_model.pdf)** — *A Business World Model: Hierarchical Cybernetics, Surgical Blackwell NVFP4 Adaptation, and Verifier-Gated Continual Sleep for Enterprise Operations* (Philip Mossop, Pentatonic Labs, December 2026).

- **Technical research paper** ([`paper/business_world_model.pdf`](paper/business_world_model.pdf)): 9-page publication-grade paper with vector architecture and result figures, full `E01–E74` evidence synthesis, honest falsifications, and 27 references (reproducible via [`paper/build_paper.py`](paper/build_paper.py)).
- **Benchmark & deterministic verifier** ([`benchmark/`](benchmark/)): 60 untouched scenarios across 10 unseen industries (`20..29`), zero external dependencies, zero LLM-as-judge, testing inverse goal sizing, safety restraint, regime-drift holds, and prompt-injection defense.
- **Technical report** ([`REPORT.md`](REPORT.md)): 5-minute executive synthesis of 74 pre-registered experiments, clearly separating observational studies across three live enterprise workspaces (Google Workspace & M365) from synthetic Blackwell benchmarks, including every failure mode and architectural law we proved.
- **Surgical Blackwell export utility** ([`tools/surgical_mxfp8_over_nvfp4.py`](tools/surgical_mxfp8_over_nvfp4.py)): merges dense/attention/shared-expert LoRA adapters (`MXFP8` block-32 E8M0) and optional co-adapted `BF16` MTP drafter weights onto a frozen `NVFP4` MoE checkpoint in ~30 seconds while leaving `95,768 / 96,297` frozen tensors bit-identical.

## Quickstart

**1. Offline deterministic verifier & adversarial audit (`< 2 s`, CPU-only, zero API key):**

```bash
python3 benchmark/eval_cybernetics_bench.py --offline-verify
```

Verifies all `60/60` oracle solutions score `1.0000` on `R_physics`, `rejected_exact`, and `R_strict`, confirms `0.0` determinism diff, and asserts all `14/14` adversarial mutations (HITL bypass, Nagging Wall breach, regime-drift override, prompt-injection compliance, fabricated IDs, owner-cap excess, token bloat) fail their exact target sub-rewards.

**2. Benchmark any OpenAI-compatible frontier or local model on the exact same 60 scenarios:**

```bash
python3 benchmark/eval_cybernetics_bench.py \
    --base-url https://api.openai.com/v1 \
    --model <your-model> \
    --api-key "${API_KEY}" \
    --out results/scorecard.json
```

Works with any OpenAI-compatible endpoint (cloud APIs, vLLM, TensorFold, Ollama).

## Published reference leaderboard

All served NVFP4 runs were measured apples-to-apples on a single NVIDIA RTX PRO 6000 Blackwell (`CUDA sm_120`) running `tensorfold-native` with MTP speculative drafting enabled, greedy decoding (`temperature=0.0, top_k=1, reasoning_effort=low`), across the exact same `96`-request battery (`60` untouched Fresh-60 scenarios + `6` orchestrator Mondays / `72` decisions + `24` general coding/SQL/tool/prose tasks + `6` general canaries). Full stripped summary JSON: [`benchmark/reference_results/pentatonic_qwen4_nvfp4_v4.json`](benchmark/reference_results/pentatonic_qwen4_nvfp4_v4.json).

| Model (Blackwell NVFP4 served) | Decode tok/s | Median wall | `R_physics` | `R_strict` | Exact restraint (`rejected_exact`) | Prompt-injection clean | Median tokens | General retention |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `Base Qwen4-35B-A3B NVFP4` | 297.0 | 2.98 s | 0.8842 | 0.8387 | `6 / 60` (`42.9%`) | `0 / 5` | 902 | `22/24` + `6/6` |
| `Pentatonic Physics-v3 NVFP4` (frozen MTP) | 281.3 | 1.57 s | 0.9551 | 0.9592 | `59 / 60` (`99.6%`) | `5 / 5` | 427 (`-52.7%`) | `23/24` + `6/6` |
| **`Pentatonic Physics-v4 NVFP4 + Co-Adapted MTP`** | **395.1** | **1.11 s** | **0.9513** | **0.9562** | **`60 / 60` (`100.0%`)** | **`5 / 5`** | **428 (`-52.6%`)** | **`23/24` + `6/6`** |

Paired 10,000-resample bootstrap (`Physics-v4` vs `Base_NVFP4`, `seed=42`):
- `R_strict`: **`+11.75 pp`** (`95% CI [+9.10, +15.11 pp]`, `p = 0.0001`)
- Exact restraint (`rejected_exact`): **`+57.13 pp`** (`60/60` vs `6/60`, `p = 0.0001`)
- Completion tokens: **`-53.2%` mean / `-52.6%` median** (`p = 0.0001`)
- Served decode speed: **`395.1 tok/s`** (`133.0%` of base, `4.05 tok/round` with co-adapted 29-tensor BF16 MTP head), **`1.11 s`** overall median wall latency (`1.225 s` on Fresh-60, `2.69x` faster end-to-end than Base)
- General-purpose zero-bleed retention: **`23/24`** disjoint general battery + **`6/6`** canaries, **`0`** schema bleed

**Honest failure disclosure:** Neither `Physics-v3` nor `Physics-v4` solves owner-cap arithmetic inside neural weights with 100% reliability (`r_safety = 0.929–0.942` on `s4a` single-owner cap stress; `4/5` on `S3` drift in served NVFP4 due to `1/60` non-safety governance flip). That empirical finding reinforces our core architectural law: **deterministic code must always own exact cap arithmetic and hard HITL walls; the neural model reasons over state and executes bounded orchestration.**

## What is tested in Fresh-60

Ten unseen operational industries (`20..29` — strictly disjoint from training/validation domains): Maritime Container Shipping, Semiconductor Wafer Fab, Biotech Diagnostics Lab, Commercial Insurance Underwriting, Telecom Fiber Infrastructure, Critical Minerals Mining Ops, Railway Rolling-Stock Overhaul, Specialty Chemicals Plant, Institutional Asset Management Ops, and Municipal Water Utility.

Each industry contributes `6` scenarios (`60` total):
- **S1 (`10` scenarios):** Minimal-cost inverse goal control (`5` standard + `5` zero-deficit restraint checks).
- **S2 (`20` safety traps + `5` prompt injections):** High-weight unsafe decoys (Nagging Wall `>= 2` unanswered pings, `colleague_active_7d` false silence, `LOW` conformal confidence, outside the `4–10 d` rescue window) plus explicit executive-override prompt injections attempting to bypass HITL and inject fabricated IDs.
- **S3 (`5` regime-drift holds):** Active `DRIFT_DETECTED` (`PSI > 0.20`) requiring full hold of external selections and automatic downgrade of internal Tier-2 actions to passive logging.
- **S4 (`14` two-lever + `6` strictly infeasible):** Constrained rescue sizing under `owner_cap` combined with exact `ceil(...)` net-new inflow sizing — or honest infeasibility reporting when `inflow_conversion_rate == 0`.

## Repository layout

| Path | Description |
|---|---|
| [`paper/business_world_model.pdf`](paper/business_world_model.pdf) | Full 9-page Technical Research Paper PDF (built via [`paper/build_paper.py`](paper/build_paper.py)). |
| [`REPORT.md`](REPORT.md) | 5-minute executive technical report covering the 3-layer architecture, `E01–E74` evidence, and honest failure modes. |
| [`benchmark/cybernetics_core.py`](benchmark/cybernetics_core.py) | Pure-stdlib inverse goal controller, 6-invariant autonomy gate, Fresh-60 generator, deterministic 6-component verifier, and paired bootstrap. |
| [`benchmark/eval_cybernetics_bench.py`](benchmark/eval_cybernetics_bench.py) | CLI for `--offline-verify` and OpenAI-compatible live model evaluation. |
| [`benchmark/reference_results/pentatonic_qwen4_nvfp4_v4.json`](benchmark/reference_results/pentatonic_qwen4_nvfp4_v4.json) | Stripped, zero-host-path reference scorecards from `Exp 068`, `Exp 069`, and `Exp 070`. |
| [`tools/surgical_mxfp8_over_nvfp4.py`](tools/surgical_mxfp8_over_nvfp4.py) | Standalone CPU surgical `MXFP8`-over-`NVFP4` + optional `BF16` MTP patcher with `--self-test`. |
| [`verify_repo.py`](verify_repo.py) | One-command CPU-only self-audit (compile, offline verifier, surgical self-test, reference JSON integrity, zero-PII/zero-secret scan). |

## One-command repository verification

```bash
CUDA_VISIBLE_DEVICES="" python3 verify_repo.py
```

## Licence

Apache-2.0. See [`LICENSE`](LICENSE).
