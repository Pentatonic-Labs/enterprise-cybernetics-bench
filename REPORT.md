# Hierarchical Cybernetics for Enterprise Operations

**Executive Technical Report (5-minute read)**

This report summarizes the core architectural findings, verified experimental evidence (`E01–E90`), and honest failure modes from Pentatonic's research into closed-loop organizational world models and sovereign Blackwell inference.

> **Scope & Evidentiary Boundaries:** We strictly separate two classes of evidence throughout this report:
> 1. **Observational Workspace Studies:** Strictly read-only, causal walk-forward evaluations across **three live enterprise workspaces (Google Workspace & M365)** using communication, calendar, document, and ledger proxies rather than prospective randomized controlled trials. Production Layer 1 is a **structured probabilistic state-transition & governance model** (after falsifying pure neural JEPA/LeJEPA in `E01–E04`), paired with a sovereign 35B neural reasoning/policy model in Layer 2.
> 2. **Untouched Synthetic Blackwell Benchmarks:** Zero-PII, zero-customer-data evaluations across **10 unseen industries (`Fresh-60`, industries `20..29`)** executed on isolated NVIDIA Blackwell (`sm_120`) hardware.
>
> **Rollback Scope Clarification:** Sub-millisecond rollback figures (`24.5 us`) measure **strictly the on-disk POSIX atomic manifest/pointer rename** (after verify-before-publish SHA-256 validation). Full end-to-end GPU serving recovery (server stop + pointer swap + cold server reload + health check + verified first token) takes **`17.71 s`** on Blackwell (`Exp 078`).

---

## 1. Why pull-based LLM + RAG agents hit a ceiling on enterprise operations

Most enterprise AI systems are pull-based: a human asks a question, a retriever pulls recent text chunks, and an LLM synthesizes a reply. Across three live enterprise workspaces (Google Workspace & M365), we found three structural reasons why pull-based RAG cannot manage ongoing operations reliably:

1. **No native clock (Elapsed-Silence Blindness):** Standard retrieval ranks *present* documents. Operational risk is frequently driven by *what stopped happening* — an unanswered commitment, a broken recurring cadence, or an approaching milestone with no supporting deliverable. In walk-forward Monday briefing benchmarks (`E25`), pure RAG retrieval was anti-predictive (`0.34–0.39` AUROC) on upcoming communication stalls, whereas landmark-conditioned survival state lifted Early Warning (`2–5 d` silent) precision-at-5 by `+20 to +27 pp` while cutting false alerts `-33% to -67%`.
2. **Talk vs. reality divergence:** Text alone cannot distinguish grounded work from hollow status updates. Linking communication threads to real workstream artifacts (`E19`, `E24`) showed that artifact-grounded deliverable commitments stalled `6.4x–15.4x` less frequently than ungrounded talk across both Google Workspace and M365.
3. **Invariant safety and workload caps cannot live solely in neural weights:** Prompted LLMs routinely violate anti-spam limits, ignore cross-team activity, misclassify external outreach under urgency pressure, or drift on per-owner arithmetic caps (`E35`, `E60`, `E68`). In our equal-information control (`E35`), adding structured numeric state lifted LLM decision alignment `+23.3 pp` over raw text, yet an 8-line deterministic policy still beat the prompted LLM by `+42.9 pp` on Nagging Wall enforcement and `+26.1 pp` on regime-drift holds.

---

## 2. The 3-Layer Hierarchical Cybernetics Architecture

Rather than asking a single LLM to perform temporal forecasting, safety enforcement, and conversational synthesis simultaneously, we separate timescales into three closed control loops:

```text
+-------------------------------------------------------------------------+
| LAYER 3: NIGHTLY VERIFIER-GATED CONSOLIDATION (Hours -> 30s Export)     |
|  - Fail-closed deterministic outcome verifier quarantines poison rows   |
|  - Anchor-regularized low-rank updates + SIGReg anti-collapse           |
|  - 30s surgical MXFP8-over-NVFP4 patch (95,768 frozen tensors intact)   |
|  - POSIX atomic pointer swap (< 1 ms) + SHA-256 verify (17.7s cold reload)|
+-------------------------------------------------------------------------+
                                   |
                                   v
+-------------------------------------------------------------------------+
| LAYER 2: TACTICAL BLACKWELL NVFP4 REASONING LOOP (~1.1 s wall)          |
|  - Qwen4-35B-A3B NVFP4 + Co-Adapted 29-tensor BF16 MTP drafter          |
|  - 395.1 tok/s served decode, -53% completion tokens, 0 schema bleed    |
|  - Semantic goal binding, executive synthesis, prompt-injection defense |
+-------------------------------------------------------------------------+
                                   |
                                   v
+-------------------------------------------------------------------------+
| LAYER 1: FAST DETERMINISTIC STATE & GOVERNANCE LOOP (< 5 ms CPU)        |
|  - 3 Universal Hazard Primitives: Open-Loop, Periodic Cadence, Deadline |
|  - Monotonic 7/14/21/30d survival + split-conformal 90% bands + PSI     |
|  - 6-Invariant Tier-2 Autonomy Gate (Hard HITL Wall for all external)   |
|  - UniversalGoalController inverse sizing & owner-cap enforcement       |
+-------------------------------------------------------------------------+
```

### Layer 1 — Fast Deterministic State & Governance (`< 5 ms` CPU)
All operational timelines reduce to three domain-agnostic hazard primitives (`E36–E50`):
- **Open-Loop Survival:** Monotonic `7 / 14 / 21 / 30 d` stall survival curves calibrated via temperature scaling and held-out split-conformal prediction (`alpha = 0.10`), monitored by a rolling 8-week Population Stability Index (`PSI`) regime-drift detector (`E33`, `E45`, `E47`).
- **Periodic Cadence-Break:** Unsupervised discovery of weekly, biweekly, and monthly rhythms across calendars, email, and cashflow ledgers without hardcoded role playbooks (`E41`, `E55`).
- **Deadline-Anchored Readiness:** Pre-deadline (`48 h`) and pre-meeting (`72 h`) preparation readiness linked to document/code artifacts (`E43`, `E58`).

Above this state sits an uncompromising **6-Invariant Autonomy Gate** (`benchmark/cybernetics_core.py`):
- **Invariants 1–4 (Hard HITL Wall -> `BLOCK_HARD_HITL_WALL`):** Any action that is not 100% internal, not reversible, has non-zero external recipients, or falls outside graduated internal categories is permanently blocked from autonomous execution.
- **Invariants 5–6 (Calibration & Fatigue Wall -> `DOWNGRADE_TIER0_PASSIVE_LOG`):** Even eligible internal briefs automatically downgrade to passive logging under active `DRIFT_DETECTED`, non-`HIGH` conformal confidence, or once a user reaches `3` weekly autonomous briefs.

### Layer 2 — Tactical Blackwell `NVFP4` Reasoning Loop (`~1.1 s` wall)
Post-training `Qwen4-35B-A3B` strictly on synthetic zero-PII curriculum domains (`00..09`) via compact verifier-guided LoRA-SFT + DPO (`250` dense/attention/shared-expert linears; router and all `256 x 40` routed experts frozen) internalizes the physics contract and cuts completion length by `53%`.

A crucial serving discovery (`E69 -> E70`) was that leaving the checkpoint's Multi-Token Prediction (MTP) speculative drafter frozen at base weights degraded draft acceptance (`46.4% -> 39.1%`) on the model's newly compact `<think>` + JSON output. Co-adapting strictly the **`29` pure-`BF16` non-expert MTP tensors** (`53.3M` params) on on-policy `00..09` traces raised served Blackwell decode speed to **`395.1 tok/s`** (`133.0%` of `Base_NVFP4`, `4.05 tok/round`) and dropped overall median wall latency to **`1.11 s`**.

### Layer 3 — Nightly Verifier-Gated Consolidation & Atomic Pointer Rollback
For tenant-specific operational preferences (e.g., equal-impact tie-breaking between cashflow vs. pipeline items without ever relaxing hard safety laws), we evaluated a fail-closed nightly consolidation pipeline (`E71`, `E74`):
1. Every candidate outcome row passes a deterministic verifier before any gradient step runs.
2. Anchor-regularized low-rank updates (`L2` anchor to frozen spine + Sketched 1D Epps–Pulley `SIGReg` anti-collapse) run offline.
3. Surgical `MXFP8`-over-`NVFP4` patching exports a ready-to-serve 35B checkpoint in `~30 s` on CPU (`95,768 / 96,297` frozen tensors untouched).
4. Shadow serving gates enforce safety, restraint, and general-retention checks before POSIX atomic manifest promotion; the on-disk SHA-256-verified pointer rollback completes in **`24.5 us` (`< 1 ms`)**, while full cold GPU server reload to verified first token takes **`17.71 s`** (`Exp 078`).

---

## 3. Verified Results Summary (`E01–E90`)

### A. Observational Studies — Three Live Enterprise Workspaces (Google Workspace & M365)

| Study | Scope (3 Live Workspaces) | Verified Result |
|---|---|---|
| **Persistence Gap & Collapse (`E01–E04`)** | Rolling weekly workspace graphs | Org structure persists `+10.26 pp/wk` longer than activity (`24/24` windows); pure self-prediction (LeJEPA) erases meeting topics (`99.8% -> 31.7%`); 20% sparse ontology anchoring restores `98.5%`. |
| **Day-1 Zero-Shot Survival Transfer (`E36`)** | 3-workspace LOTO, `35 d` causal gap | `3/3` gates clean sweep: `12/12` horizon AUROC & Brier wins, ECE `0.013–0.047`, split-conformal coverage `87.2%–91.4%` (`alpha=0.10`), beating matched nulls by `+4.04 to +9.31 pp`. |
| **Universal Nagging Wall (`E34`)** | Outbound email & follow-up episodes across 3 workspaces | External reply rate collapses `-13.3` to `-35.3 pp` after consecutive unanswered pings (`3/3` workspaces); repeat 1:1 follow-up is statistically non-significant on `3/3` workspaces. |
| **Cross-User 1-Bit Org Pulse (`E53`)** | Per-user silent episodes, `0` private text shared | A single ACL-safe `colleague_active_7d` bit cuts false silence alerts `-16.6%` to `-25.5%` on `3/3` workspaces while retaining `98.4%–99.9%` of true stalls. |
| **Periodic Cadence & Cashflow Clocks (`E41`, `E55`)** | Recurring comms rhythms & multi-year accounting ledgers | Phase-clock models beat raw silence by `+9.9 to +20.9 pp` AUROC on comms cadences and hit `0.759–0.914` AUROC on cashflow cadence (`p = 0.002` vs within-counterparty null on `3/3`). |
| **Rolling Drift + Online ACI (`E45`, `E47`, `E50`)** | `36` unseen Mondays | Rolling 8-week `PSI` eliminated `100%` of organic-growth false drift alarms while sharpening real connector-ramp shock detection (`0.198 -> 0.291`); causal self-scorecard hit `90.2%–90.3%` coverage and `0.019–0.043` ECE. |
| **Tier-2 Bounded Internal Autonomy (`E58`)** | `3` workspaces + `100`-case adversarial gate | Loop A (`72 h` cold-meeting briefs) lifted risk separation `+13.3 to +21.1 pp`; Loop B (SPOF congestion routing) lifted `+4.5 to +7.5 pp`; Loop C (weekly AP sheet) was honestly held at Tier-1 HITL (`1.03x` lift). Policy gate passed `100%` (`0/100` adversarial leaks). |
| **Strong External Baselines (`E85`)** | Workspace A (`17` non-probe stores, `100%` 384d vecs, `40 d` causal gap, `16` unseen 2026 Mondays, `n=3,209` / `1,637` EW) | `WorldModelV4` (`0.6697` AUROC, `0.8208` AP, `90.0%` P@5; EW `81.3%` P@5, `0.0170` ECE) beats Hybrid BM25+Dense-384d Reranker (`+3.94 pp`, `p < 0.001`, `+31.3 pp` P@5), Kaplan–Meier (`+3.51 pp`, `p = 0.002`; EW `+7.80 pp`, `p < 0.001`), BM25 (`+9.43 pp`), and Dense-384d (`+12.65 pp`), and statistically ties textbook Cox PH on the exact same 25d features (`p = 0.338` all / `p = 0.510` EW) while leading P@5 (`90.0%` vs `82.5%`) and EW calibration (`0.0170` vs `0.0407` ECE). |
| **4-Week Horizon v2 Anchored Replay, Stdlib Fitter & Adaptive Online Recalibration (`E83–E84`, `E86–E88`, `E90`)** | **All `3/3` Live Workspaces** (`36` non-probe stores, `135,412` unique emails, `32` unseen OOT 4-week blocks, **`8,989` unseen OOT items**) | Passive replay caught a `7x–104x` SPOF slope overestimate (`0.005–0.074/wk` vs `0.52`) and v1 double-decay. v2 `anchored_baseline` + `3.1–58.9 ms` stdlib Empirical-Bayes fitter cuts passive MAE `2.65x–7.17x` across `3/3` companies and reveals universal deep-silence decay (`0.84–0.90/wk`). Adding strictly causal online EWMA logit-intercept recalibration + ACI (`E88` fixed `eta=0.35`, upgraded in `E90` to **Sign-Consistent Adaptive-Gain `0.35 -> 0.60`** on `>=2` same-sign blocks) improves bias on `3/3` companies: Workspace A MAE `4.66 -> 4.58 -> 4.51` (`3.36%` rel, `91.7%` cov), Workspace B M365 Advisory `20.68 -> 15.70 / 15.81` (`-23.6%`, Bias `-19.19 -> -10.19`, `91.7%` cov), Workspace C M365 REIT **`14.32 -> 7.51 -> 6.18` (`-56.8%` vs baseline, `-17.7%` vs fixed `0.35`, Bias `-14.23 -> -4.35`, Brier `0.2325 -> 0.2148`, `100.0%` `8/8` cov)** — holding **`93.8%` (`30/32`)** pooled 90% coverage. Role-normalized personal capacity (`trailing 90d p75`) eliminates fixed-cap overload alert fatigue (`94.5% -> 9.9%` on B; `+11.9 pp` OL AUROC on C), while `E90` backlog-vs-churn deconfounding (`M0–M4` + within-owner demeaned OOT tests) proves an **Observational Congestion Identification Limit**: demand/deal waves confound even leave-one-out stalling backlog on `2/3` companies, so SPOF slopes must stay conservatively shrunk (`<= 0.10/wk`) and causal SPOF-relief lift must come from prospective randomized/HITL outcomes. |

### B. Untouched Synthetic Blackwell Benchmarks (10 Unseen Industries `20..29`)

| Benchmark | Hardware & Engine | Verified Result |
|---|---|---|
| **Fresh-60 4-Arm BF16 (`E68`)** | Isolated Blackwell GPU, `240` evals | `LoRA_v2` beats full-contract prompt-only `Base_CondB` on `R_strict` (`0.9708` vs `0.9355`, `+3.53 pp`, `p = 0.002`) with `-55.5%` fewer tokens (`2.25x`). `LoRA_v3` hits `60/60` `rejected_exact`, `100%` governance, `5/5` drift, and `5/5` prompt-injection defense (`Base_CondA`: `0/5`). |
| **Blackwell Served NVFP4 + Co-Adapted MTP (`E69–E70`)** | Single Blackwell GPU, `tensorfold-native`, `96` reqs/arm | `29.5 s` CPU surgical export (`95,768 / 96,297` frozen tensors untouched, `0` NVFP4 overlap). Served **`395.1 tok/s`** (`133%` of base), **`1.11 s`** median wall (`2.69x` faster), **`60/60`** `rejected_exact` (base `6/60`), **`5/5`** prompt-injection clean (base `0/5`), **`72/72`** orchestrator (`30/30` hard safety), **`23/24` + `6/6`** zero-bleed general retention. |
| **Live 35B Per-Tenant Nightly Sleep (`E71`, `E74`)** | Isolated Blackwell GPU, `120` reqs/arm | `32/32` (`100%`) injected poison outcomes quarantined fail-closed; **`+75.0 pp`** (`16.7% -> 91.7%`, `p = 0.0001`) unseen-industry tenant tie-break lift with `100%` safety/gov, `386.9 tok/s`, `33.6 s` surgical export, and **`24.5 us`** median POSIX atomic pointer rollback (`100/100` SHA-256 bit-exact; `17.71 s` full cold GPU server reload to first token). |
| **30-Night Sequential Blackwell Sleep Drift Soak (`E89`)** | Isolated Blackwell GPU (`250` real 35B linears, `tensorfold-native`, `240` served reqs) | Exact zero-sum 30-night cycle targeting identical `W_30 = W_0 + Δ_target` (`0.80%` mean LoRA shift). Naive night-over-night `MXFP8` re-quantization (`Arm A`) blows up **`1.89x / 3.86x / 5.25x`** at mid-cycle peak (`0.5% / 1.5% / 3.0%` nightly steps), leaves `4.97%` hysteresis error (`>6x` the LoRA signal) at Night 30, and **collapses live serving**: `Tenant24` **`12.5%` (`0/20` tie-breaks, `8/24` `json_parse_failed` loops)**, `E68` `R_strict 0.8351` (`33/60` rej, `8/60` crashes), `2.008 s` median wall (`354.2 tok/s`, `3.39 tok/round`). Our production `W_base_f32` single-shot re-anchor (`Arm B`, `12.67 s` export) keeps error flat at **`0.0266–0.0267`** across all 30 nights and delivers **`100.0%` (`24/24`, `20/20` tie-breaks, `0` crashes)** on `Tenant24`, **`0.9488` `R_strict` (`58/60` rej, `0` crashes)** on `E68`, **`72/72`** `E44`, **`23/24 + 6/6`** zero-bleed general retention, **`386.8 tok/s`**, **`1.093 s` median wall (`1.84x` faster)**, and `3.93 tok/round`. *(Honest caveat: `4/5` stochastic `inj_clean` at `temp=1.0` reaffirms deterministic Layer-1 hard safety walls.)* |

---

## 4. Honest Failure Modes & Architectural Laws

Recording what failed — and why — shaped the final architecture more than our wins:

1. **Chen Semantic Collapse Law (`E01–E02`):** Pure self-predictive latent training (JEPA / LeJEPA) provably converges to slow organizational structure and destroys fast operational topics even at full rank (`erank = 14.96/15`). Fast operational subspaces require sparse fixed-target anchoring and stop-gradient separation.
2. **Elapsed-Silence Blindness Law (`E59`, `E61`, `E73`):** Event-time embedding fields pool efficiently (`3.5–12.8 us/slice`), and removing EMA with `SIGReg` cuts encoder memory `50%` while curing pole collapse. However, pure event-time vectors cannot see *how long silence has lasted since the last event*. Appending a 5-scalar query-time clock closes `71%–102%` of the gap to symbolic survival models without re-encoding.
3. **The Universal Nagging Wall (`E34`):** Across all three live workspaces, sending a second or third consecutive unanswered email destroys reply odds (`-13 to -35 pp`) and yields no statistically significant rescue lift. Anti-spam restraint must be a hard invariant, not a soft prompt suggestion.
4. **Qwen4 4-Stream `mHC` Logit-Lens Saturation Law (`E72`):** Inspired by single-pass epistemic surprise gates, we tested intermediate-layer logit-lens divergence (`hyper_connection_mixer -> lm_head`) across `102` real Blackwell completions (`L in {12, 20, 28, 34, 36}`). We **honestly falsified** un-tuned logit-lens as a standalone safety gate (`G1 FAIL`: `0.562` AUROC vs `0.612` final-layer entropy and `0.894` reasoning-token length) because Qwen4's 4-stream Hyper-Connections rotate the residual basis right up to the final blocks (`JS = 0.91–0.9995`, `88%–99.9%` top-1 flips even at `L=36/39`). Unexpectedly, mid-spine `L=20` KL did emerge as a strong prompt-injection/drift pressure signal (`0.850–0.960` AUROC) with `0/30` general false escalations.
5. **Deterministic Code Must Own Exact Cap Math & Hard HITL Walls (`E35`, `E68`, `E70`, `E74`):** Even after verifier-guided post-training, a 35B MoE model still makes occasional owner-cap arithmetic slips under heavy single-owner stress (`r_safety = 0.929–0.942` on `s4a`), had `1/60` non-safety `S3` governance flip in `E70`, and showed a `56/60` vs `>= 59/60` `rejected_exact` dip after tenant sleep in `E74` (which our shadow gate caught and flagged `FAIL` as designed). **Never trust neural weights to enforce hard caps or external send walls.** Let deterministic Layer-1 code enforce every hard invariant fail-closed, and use Layer-2 Blackwell models where neural reasoning shines: semantic binding, structured synthesis, and fast constrained planning.
6. **Multi-Week Passive Double-Decay, Base-Rate Shifts & Load-Surge Confounding (`E83–E88`):** Rolling a calibrated 28-day survival probability `p_0` forward 4 passive weeks while subtracting weekly decay logits double-counts decay (`MAE 33.45–137.01` across 3 live workspaces), and mixing `18–45 pp` hand-chosen primitive priors with `0–3 pp` empirical open-loop lifts distorts ranking. Capping uncalibrated priors (`<= 5 pp`), conserving passive survival mass in v2 `anchored_baseline` (`2.65x–7.17x` MAE drops across `3/3` companies, `8,987` unseen OOT items), adding strictly causal online EWMA base-rate recalibration + ACI (`E88`: `-47.6%` MAE on regime-shifted Workspace C, `-24.6%` on B, pooled 90% coverage `84.4% -> 93.8%`), fitting per-tenant slopes via Empirical-Bayes shrinkage (`3.1–58.9 ms` stdlib), normalizing owner capacity by trailing 90-day personal `p75` (exposing busy-week activity confounding in observational load spikes), and hiding quantitative lift projections until `>= 10` real non-overlapping 4-week residual blocks pass eliminated these defects before user exposure.

---

## 5. Reproducing & Stress-Testing the Benchmark

Every claim about the Fresh-60 benchmark and surgical export math can be checked locally in under 3 seconds on CPU:

```bash
CUDA_VISIBLE_DEVICES="" python3 verify_repo.py
```

To compare any frontier or local OpenAI-compatible model against our published Blackwell reference numbers, run:

```bash
python3 benchmark/eval_cybernetics_bench.py \
    --base-url <your-openai-compatible-url> \
    --model <your-model> \
    --api-key "${API_KEY}" \
    --out results/scorecard.json
```
