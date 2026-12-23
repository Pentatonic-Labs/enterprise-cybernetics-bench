#!/usr/bin/env python3
"""Build the Pentatonic Labs Technical Research Paper PDF via headless Chromium.

Generates `paper/business_world_model.pdf` from self-contained HTML + CSS + inline
vector SVG figures using the system's headless Chromium binary. Strictly CPU-only,
zero external Python dependencies, zero network access required.

Usage:
    CUDA_VISIBLE_DEVICES="" python3 paper/build_paper.py
"""
from __future__ import annotations

import os
from pathlib import Path
import shutil
import subprocess
import tempfile

os.environ["CUDA_VISIBLE_DEVICES"] = ""

PAPER_DIR = Path(__file__).resolve().parent
OUT_PDF = PAPER_DIR / "business_world_model.pdf"


def find_chromium() -> Path:
    """Locate a local headless-capable Chromium binary without hardcoding host paths."""
    env_bin = os.environ.get("CHROMIUM_BIN")
    if env_bin and Path(env_bin).is_file():
        return Path(env_bin)

    pw_root = Path.home() / ".cache" / "ms-playwright"
    if pw_root.is_dir():
        candidates = sorted(pw_root.glob("chromium-*/chrome-linux*/chrome"), reverse=True)
        for cand in candidates:
            if cand.is_file() and os.access(cand, os.X_OK):
                return cand

    for name in ("chromium", "chromium-browser", "google-chrome", "google-chrome-stable"):
        found = shutil.which(name)
        if found:
            return Path(found)

    snap_bin = Path("/snap/chromium/current/usr/lib/chromium-browser/chrome")
    if snap_bin.is_file():
        return snap_bin

    raise RuntimeError("No Chromium binary found. Set CHROMIUM_BIN or install Chromium.")


# ---------------------------------------------------------------------------
# Vector SVG Figure 1: Three-Layer Hierarchical Cybernetics Architecture
# ---------------------------------------------------------------------------
SVG_FIG1 = """
<svg viewBox="0 0 740 302" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Three-Layer Hierarchical Cybernetics Architecture">
  <defs>
    <marker id="arr-dark" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto-start-reverse">
      <path d="M 0 1.5 L 8.5 5 L 0 8.5 z" fill="#2A2F38"/>
    </marker>
    <marker id="arr-verm" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto-start-reverse">
      <path d="M 0 1.5 L 8.5 5 L 0 8.5 z" fill="#C84214"/>
    </marker>
    <marker id="arr-teal" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto-start-reverse">
      <path d="M 0 1.5 L 8.5 5 L 0 8.5 z" fill="#1D6F63"/>
    </marker>
  </defs>

  <!-- Outer frame -->
  <rect x="1" y="1" width="738" height="300" rx="6" fill="#FCFBFA" stroke="#E4DFDA" stroke-width="1"/>

  <!-- Left timescale spine -->
  <line x1="20" y1="28" x2="20" y2="274" stroke="#D5CEC7" stroke-width="1.2" stroke-dasharray="3,3"/>
  <circle cx="20" cy="51" r="4.2" fill="#1E3A5F"/>
  <circle cx="20" cy="148" r="4.2" fill="#C84214"/>
  <circle cx="20" cy="248" r="4.2" fill="#141414"/>

  <!-- ==================== LAYER 3 ==================== -->
  <rect x="34" y="12" width="572" height="78" rx="5" fill="#F4F7FA" stroke="#1E3A5F" stroke-width="1.25"/>
  <rect x="34" y="12" width="6" height="78" rx="2" fill="#1E3A5F"/>
  <text x="48" y="28" font-family="'IBM Plex Mono', monospace" font-size="8" font-weight="600" fill="#1E3A5F" letter-spacing="0.05em">LAYER 3 · NIGHTLY VERIFIER-GATED CONSOLIDATION</text>
  <rect x="424" y="17" width="174" height="15.5" rx="3" fill="#1E3A5F"/>
  <text x="511" y="27.5" text-anchor="middle" font-family="'IBM Plex Mono', monospace" font-size="6.6" fill="#FFFFFF">30 s EXPORT · 24.5 µs PTR SWAP</text>

  <!-- Layer 3 internal boxes -->
  <rect x="48" y="37" width="128" height="45" rx="3.5" fill="#FFFFFF" stroke="#C5D1DE" stroke-width="0.9"/>
  <text x="54" y="49.5" font-family="'Inter', sans-serif" font-size="7.8" font-weight="600" fill="#141414">Fail-Closed Verifier</text>
  <text x="54" y="60.5" font-family="'Inter', sans-serif" font-size="6.9" fill="#4B5563">Quarantines 100% poison</text>
  <text x="54" y="71.5" font-family="'IBM Plex Mono', monospace" font-size="6.4" fill="#1E3A5F">32/32 live · 1,080/1,080 CPU</text>

  <line x1="176" y1="59.5" x2="186" y2="59.5" stroke="#2A2F38" stroke-width="1.1" marker-end="url(#arr-dark)"/>

  <rect x="188" y="37" width="134" height="45" rx="3.5" fill="#FFFFFF" stroke="#C5D1DE" stroke-width="0.9"/>
  <text x="194" y="49.5" font-family="'Inter', sans-serif" font-size="7.8" font-weight="600" fill="#141414">Anchored LoRA + SIGReg</text>
  <text x="194" y="60.5" font-family="'Inter', sans-serif" font-size="6.9" fill="#4B5563">Frozen-teacher KL + L2</text>
  <text x="194" y="71.5" font-family="'IBM Plex Mono', monospace" font-size="6.4" fill="#1E3A5F">1D Epps–Pulley (erank 6.58)</text>

  <line x1="322" y1="59.5" x2="332" y2="59.5" stroke="#2A2F38" stroke-width="1.1" marker-end="url(#arr-dark)"/>

  <rect x="334" y="37" width="124" height="45" rx="3.5" fill="#FFFFFF" stroke="#C5D1DE" stroke-width="0.9"/>
  <text x="340" y="49.5" font-family="'Inter', sans-serif" font-size="7.8" font-weight="600" fill="#141414">Surgical MXFP8 Patch</text>
  <text x="340" y="60.5" font-family="'Inter', sans-serif" font-size="6.9" fill="#4B5563">250 linears + 29 MTP</text>
  <text x="340" y="71.5" font-family="'IBM Plex Mono', monospace" font-size="6.4" fill="#1E3A5F">95,768 NVFP4 untouched</text>

  <line x1="458" y1="59.5" x2="468" y2="59.5" stroke="#2A2F38" stroke-width="1.1" marker-end="url(#arr-dark)"/>

  <rect x="470" y="37" width="128" height="45" rx="3.5" fill="#FFFFFF" stroke="#C5D1DE" stroke-width="0.9"/>
  <text x="476" y="49.5" font-family="'Inter', sans-serif" font-size="7.8" font-weight="600" fill="#141414">Stage-2 Shadow Gate</text>
  <text x="476" y="60.5" font-family="'Inter', sans-serif" font-size="6.9" fill="#4B5563">Held-out safety &amp; bleed</text>
  <text x="476" y="71.5" font-family="'IBM Plex Mono', monospace" font-size="6.4" fill="#1E3A5F">POSIX atomic SHA-256</text>

  <!-- ==================== LAYER 2 ==================== -->
  <rect x="34" y="108" width="572" height="80" rx="5" fill="#FBF5F1" stroke="#C84214" stroke-width="1.25"/>
  <rect x="34" y="108" width="6" height="80" rx="2" fill="#C84214"/>
  <text x="48" y="124" font-family="'IBM Plex Mono', monospace" font-size="8" font-weight="600" fill="#C84214" letter-spacing="0.05em">LAYER 2 · TACTICAL BLACKWELL NVFP4 REASONING LOOP</text>
  <rect x="442" y="113" width="156" height="15.5" rx="3" fill="#C84214"/>
  <text x="520" y="123.5" text-anchor="middle" font-family="'IBM Plex Mono', monospace" font-size="7.1" fill="#FFFFFF">1.11 s WALL · 395.1 tok/s</text>

  <rect x="48" y="134" width="176" height="45" rx="3.5" fill="#FFFFFF" stroke="#E8C6B8" stroke-width="0.9"/>
  <text x="55" y="146.5" font-family="'Inter', sans-serif" font-size="7.8" font-weight="600" fill="#141414">Qwen4-35B-A3B (tensorfold-native)</text>
  <text x="55" y="157.5" font-family="'Inter', sans-serif" font-size="6.9" fill="#4B5563">Frozen NVFP4 MoE (256×40 experts)</text>
  <text x="55" y="168.5" font-family="'IBM Plex Mono', monospace" font-size="6.6" fill="#C84214">MXFP8 dense/attn · -53% tokens</text>

  <line x1="224" y1="156.5" x2="238" y2="156.5" stroke="#C84214" stroke-width="1.1" marker-end="url(#arr-verm)"/>

  <rect x="240" y="134" width="172" height="45" rx="3.5" fill="#FFFFFF" stroke="#E8C6B8" stroke-width="0.9"/>
  <text x="247" y="146.5" font-family="'Inter', sans-serif" font-size="7.8" font-weight="600" fill="#141414">Co-Adapted BF16 MTP Drafter</text>
  <text x="247" y="157.5" font-family="'Inter', sans-serif" font-size="6.9" fill="#4B5563">29 non-expert tensors (53.3M params)</text>
  <text x="247" y="168.5" font-family="'IBM Plex Mono', monospace" font-size="6.6" fill="#C84214">4.05 tok/round · +33% vs Base</text>

  <line x1="412" y1="156.5" x2="426" y2="156.5" stroke="#C84214" stroke-width="1.1" marker-end="url(#arr-verm)"/>

  <rect x="428" y="134" width="170" height="45" rx="3.5" fill="#FFFFFF" stroke="#E8C6B8" stroke-width="0.9"/>
  <text x="435" y="146.5" font-family="'Inter', sans-serif" font-size="7.8" font-weight="600" fill="#141414">Bounded Semantic Synthesis</text>
  <text x="435" y="157.5" font-family="'Inter', sans-serif" font-size="6.9" fill="#4B5563">Goal binding · Injection defense (5/5)</text>
  <text x="435" y="168.5" font-family="'IBM Plex Mono', monospace" font-size="6.6" fill="#C84214">60/60 restraint · 0 schema bleed</text>

  <!-- ==================== LAYER 1 ==================== -->
  <rect x="34" y="206" width="572" height="84" rx="5" fill="#F5F5F4" stroke="#141414" stroke-width="1.25"/>
  <rect x="34" y="206" width="6" height="84" rx="2" fill="#141414"/>
  <text x="48" y="222" font-family="'IBM Plex Mono', monospace" font-size="8" font-weight="600" fill="#141414" letter-spacing="0.05em">LAYER 1 · FAST DETERMINISTIC TEMPO &amp; GOVERNANCE ENGINE</text>
  <rect x="442" y="211" width="156" height="15.5" rx="3" fill="#141414"/>
  <text x="520" y="221.5" text-anchor="middle" font-family="'IBM Plex Mono', monospace" font-size="7.1" fill="#FFFFFF">&lt; 1.5 ms CPU · 56 µs SOLVER</text>

  <rect x="48" y="232" width="176" height="49" rx="3.5" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="0.9"/>
  <text x="55" y="244.5" font-family="'Inter', sans-serif" font-size="7.8" font-weight="600" fill="#141414">3 Universal Hazard Primitives</text>
  <text x="55" y="255" font-family="'Inter', sans-serif" font-size="6.9" fill="#4B5563">Open-Loop Survival (7/14/21/30d)</text>
  <text x="55" y="265" font-family="'Inter', sans-serif" font-size="6.9" fill="#4B5563">Periodic Cadence · 48/72h Deadlines</text>
  <text x="55" y="275" font-family="'IBM Plex Mono', monospace" font-size="6.5" fill="#141414">Split-conformal α=0.10 · 8wk PSI</text>

  <line x1="224" y1="256.5" x2="238" y2="256.5" stroke="#2A2F38" stroke-width="1.1" marker-end="url(#arr-dark)"/>

  <rect x="240" y="232" width="172" height="49" rx="3.5" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="0.9"/>
  <text x="247" y="244.5" font-family="'Inter', sans-serif" font-size="7.8" font-weight="600" fill="#141414">UniversalGoalController</text>
  <text x="247" y="255" font-family="'Inter', sans-serif" font-size="6.9" fill="#4B5563">Exact inverse rescue + inflow sizing</text>
  <text x="247" y="265" font-family="'Inter', sans-serif" font-size="6.9" fill="#4B5563">1-Bit ACL-Safe Org Pulse (-25% FP)</text>
  <text x="247" y="275" font-family="'IBM Plex Mono', monospace" font-size="6.5" fill="#141414">Hard owner-cap &amp; Nagging Wall</text>

  <line x1="412" y1="256.5" x2="426" y2="256.5" stroke="#2A2F38" stroke-width="1.1" marker-end="url(#arr-dark)"/>

  <rect x="428" y="232" width="170" height="49" rx="3.5" fill="#FFFFFF" stroke="#141414" stroke-width="1.05"/>
  <text x="435" y="244.5" font-family="'Inter', sans-serif" font-size="7.8" font-weight="600" fill="#B42318">6-Invariant Hard HITL Wall</text>
  <text x="435" y="255" font-family="'Inter', sans-serif" font-size="6.9" fill="#4B5563">Inv 1–4: External → BLOCK HITL</text>
  <text x="435" y="265" font-family="'Inter', sans-serif" font-size="6.9" fill="#4B5563">Inv 5–6: Drift / Cap → Tier-0 Log</text>
  <text x="435" y="275" font-family="'IBM Plex Mono', monospace" font-size="6.5" fill="#B42318">100/100 adversarial gate PASS</text>

  <!-- Vertical inter-layer arrows -->
  <line x1="252" y1="90" x2="252" y2="106" stroke="#1E3A5F" stroke-width="1.35" marker-end="url(#arr-dark)"/>
  <text x="260" y="101" font-family="'IBM Plex Mono', monospace" font-size="6.7" fill="#1E3A5F">Atomic weight promotion</text>

  <line x1="252" y1="188" x2="252" y2="204" stroke="#C84214" stroke-width="1.35" marker-end="url(#arr-verm)"/>
  <text x="260" y="199" font-family="'IBM Plex Mono', monospace" font-size="6.7" fill="#C84214">Candidate actions → deterministic verification</text>

  <line x1="138" y1="206" x2="138" y2="190" stroke="#1D6F63" stroke-width="1.35" marker-end="url(#arr-teal)"/>
  <text x="54" y="199" font-family="'IBM Plex Mono', monospace" font-size="6.7" fill="#1D6F63">Calibrated state</text>

  <!-- Right feedback column: Live Enterprise Environment -->
  <rect x="620" y="12" width="108" height="278" rx="5" fill="#F8F9FA" stroke="#D1D5DB" stroke-width="1.05"/>
  <text x="674" y="30" text-anchor="middle" font-family="'IBM Plex Mono', monospace" font-size="7.4" font-weight="600" fill="#141414">ENTERPRISE</text>
  <text x="674" y="40.5" text-anchor="middle" font-family="'IBM Plex Mono', monospace" font-size="7.4" font-weight="600" fill="#141414">ENVIRONMENT</text>
  <line x1="632" y1="48" x2="716" y2="48" stroke="#E4DFDA" stroke-width="1"/>

  <text x="674" y="66" text-anchor="middle" font-family="'Inter', sans-serif" font-size="7.3" font-weight="600" fill="#1E3A5F">Outcome Ledger</text>
  <text x="674" y="76.5" text-anchor="middle" font-family="'Inter', sans-serif" font-size="6.6" fill="#4B5563">Signed JSONL log</text>
  <text x="674" y="86" text-anchor="middle" font-family="'Inter', sans-serif" font-size="6.6" fill="#4B5563">human approvals &amp;</text>
  <text x="674" y="95.5" text-anchor="middle" font-family="'Inter', sans-serif" font-size="6.6" fill="#4B5563">resolution ground truth</text>

  <line x1="632" y1="109" x2="716" y2="109" stroke="#E4DFDA" stroke-width="0.9"/>

  <text x="674" y="128" text-anchor="middle" font-family="'Inter', sans-serif" font-size="7.3" font-weight="600" fill="#C84214">Human-in-the-Loop</text>
  <text x="674" y="138.5" text-anchor="middle" font-family="'Inter', sans-serif" font-size="6.6" fill="#4B5563">All external sends</text>
  <text x="674" y="148" text-anchor="middle" font-family="'Inter', sans-serif" font-size="6.6" fill="#4B5563">Read-only internal</text>
  <text x="674" y="157.5" text-anchor="middle" font-family="'Inter', sans-serif" font-size="6.6" fill="#4B5563">auto-briefs (≤ 3/wk)</text>

  <line x1="632" y1="173" x2="716" y2="173" stroke="#E4DFDA" stroke-width="0.9"/>

  <text x="674" y="192" text-anchor="middle" font-family="'Inter', sans-serif" font-size="7.3" font-weight="600" fill="#141414">Live Event Streams</text>
  <text x="674" y="205" text-anchor="middle" font-family="'IBM Plex Mono', monospace" font-size="6.6" fill="#4B5563">Email · Chat</text>
  <text x="674" y="215.5" text-anchor="middle" font-family="'IBM Plex Mono', monospace" font-size="6.6" fill="#4B5563">Calendar · Docs</text>
  <text x="674" y="226" text-anchor="middle" font-family="'IBM Plex Mono', monospace" font-size="6.6" fill="#4B5563">Ledgers · Tickets</text>
  <text x="674" y="241" text-anchor="middle" font-family="'Inter', sans-serif" font-size="6.6" fill="#4B5563">GWS &amp; M365</text>
  <text x="674" y="251.5" text-anchor="middle" font-family="'Inter', sans-serif" font-size="6.6" fill="#4B5563">Zero-PII ACL scope</text>

  <!-- Connectors to Enterprise Environment -->
  <line x1="620" y1="248" x2="608" y2="248" stroke="#1D6F63" stroke-width="1.35" marker-end="url(#arr-teal)"/>
  <line x1="606" y1="148" x2="618" y2="148" stroke="#C84214" stroke-width="1.35" marker-end="url(#arr-verm)"/>
  <line x1="620" y1="51" x2="608" y2="51" stroke="#1E3A5F" stroke-width="1.35" marker-end="url(#arr-dark)"/>
</svg>
"""


# ---------------------------------------------------------------------------
# Vector SVG Figure 2: Blackwell NVFP4 Serving & Verification Frontier (E69-E70)
# ---------------------------------------------------------------------------
SVG_FIG2 = """
<svg viewBox="0 0 740 232" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Blackwell NVFP4 Serving Speed and Fresh-60 Verification Frontier">
  <rect x="1" y="1" width="738" height="230" rx="6" fill="#FCFBFA" stroke="#E4DFDA" stroke-width="1"/>

  <!-- Legend at top -->
  <rect x="18" y="10" width="9.5" height="9.5" rx="2" fill="#9CA3AF"/>
  <text x="32" y="18" font-family="'Inter', sans-serif" font-size="7.8" fill="#374151">Base Qwen4-35B NVFP4</text>
  <rect x="164" y="10" width="9.5" height="9.5" rx="2" fill="#1E3A5F"/>
  <text x="178" y="18" font-family="'Inter', sans-serif" font-size="7.8" fill="#374151">Physics-v3 NVFP4 (Frozen MTP, E69)</text>
  <rect x="366" y="10" width="9.5" height="9.5" rx="2" fill="#C84214"/>
  <text x="380" y="18" font-family="'Inter', sans-serif" font-size="7.8" font-weight="600" fill="#141414">Physics-v4 NVFP4 + Co-Adapted MTP (E70)</text>
  <line x1="16" y1="26" x2="724" y2="26" stroke="#EAE4DE" stroke-width="1"/>

  <!-- ==================== PANEL A: SERVED SPEED & LATENCY ==================== -->
  <text x="18" y="41" font-family="'IBM Plex Mono', monospace" font-size="7.9" font-weight="600" fill="#141414">A. BLACKWELL SERVED DECODE &amp; END-TO-END LATENCY (96 req/arm)</text>

  <!-- Subchart A1: Decode tok/s (0 to 500) -> 115px = 500 => 0.23 px/tok -->
  <text x="108" y="56" text-anchor="middle" font-family="'Inter', sans-serif" font-size="7.4" font-weight="600" fill="#4B5563">Served Decode (tok/s, higher ↑)</text>
  <line x1="38" y1="184" x2="186" y2="184" stroke="#141414" stroke-width="0.9"/>
  <line x1="38" y1="161" x2="186" y2="161" stroke="#E5E7EB" stroke-width="0.7" stroke-dasharray="2,2"/>
  <line x1="38" y1="138" x2="186" y2="138" stroke="#E5E7EB" stroke-width="0.7" stroke-dasharray="2,2"/>
  <line x1="38" y1="115" x2="186" y2="115" stroke="#E5E7EB" stroke-width="0.7" stroke-dasharray="2,2"/>
  <line x1="38" y1="92" x2="186" y2="92" stroke="#E5E7EB" stroke-width="0.7" stroke-dasharray="2,2"/>
  <text x="33" y="187" text-anchor="end" font-family="'IBM Plex Mono', monospace" font-size="6.6" fill="#6B7280">0</text>
  <text x="33" y="164" text-anchor="end" font-family="'IBM Plex Mono', monospace" font-size="6.6" fill="#6B7280">100</text>
  <text x="33" y="141" text-anchor="end" font-family="'IBM Plex Mono', monospace" font-size="6.6" fill="#6B7280">200</text>
  <text x="33" y="118" text-anchor="end" font-family="'IBM Plex Mono', monospace" font-size="6.6" fill="#6B7280">300</text>
  <text x="33" y="95" text-anchor="end" font-family="'IBM Plex Mono', monospace" font-size="6.6" fill="#6B7280">400</text>

  <!-- Bars A1: Base 297.0 (68.3), v3 281.3 (64.7), v4 395.1 (90.9), v4 E44 457.6 (105.2) -->
  <rect x="45" y="115.7" width="26" height="68.3" rx="2" fill="#9CA3AF"/>
  <text x="58" y="111.5" text-anchor="middle" font-family="'IBM Plex Mono', monospace" font-size="6.9" fill="#374151">297.0</text>

  <rect x="79" y="119.3" width="26" height="64.7" rx="2" fill="#1E3A5F"/>
  <text x="92" y="115.2" text-anchor="middle" font-family="'IBM Plex Mono', monospace" font-size="6.9" fill="#1E3A5F">281.3</text>

  <rect x="113" y="93.1" width="26" height="90.9" rx="2" fill="#C84214"/>
  <text x="126" y="88.8" text-anchor="middle" font-family="'IBM Plex Mono', monospace" font-size="7.1" font-weight="600" fill="#C84214">395.1</text>

  <rect x="147" y="78.8" width="26" height="105.2" rx="2" fill="#E84E1B" fill-opacity="0.28" stroke="#C84214" stroke-width="1" stroke-dasharray="2.5,1.5"/>
  <text x="160" y="74.5" text-anchor="middle" font-family="'IBM Plex Mono', monospace" font-size="6.9" font-weight="600" fill="#C84214">457.6</text>

  <text x="58" y="195" text-anchor="middle" font-family="'Inter', sans-serif" font-size="6.7" fill="#4B5563">Base</text>
  <text x="92" y="195" text-anchor="middle" font-family="'Inter', sans-serif" font-size="6.7" fill="#4B5563">v3</text>
  <text x="126" y="195" text-anchor="middle" font-family="'Inter', sans-serif" font-size="6.7" font-weight="600" fill="#C84214">v4 All</text>
  <text x="160" y="195" text-anchor="middle" font-family="'Inter', sans-serif" font-size="6.7" fill="#C84214">v4 E44</text>
  <text x="112" y="211" text-anchor="middle" font-family="'IBM Plex Mono', monospace" font-size="6.8" fill="#1D6F63">+33.0% overall · 4.05 tok/rd</text>

  <!-- Subchart A2: Median Wall Latency (s) (0 to 3.5s) -> 112px = 3.5s => 32 px/s -->
  <text x="282" y="56" text-anchor="middle" font-family="'Inter', sans-serif" font-size="7.4" font-weight="600" fill="#4B5563">Median Wall Latency (s, lower ↓)</text>
  <line x1="222" y1="184" x2="342" y2="184" stroke="#141414" stroke-width="0.9"/>
  <line x1="222" y1="152" x2="342" y2="152" stroke="#E5E7EB" stroke-width="0.7" stroke-dasharray="2,2"/>
  <line x1="222" y1="120" x2="342" y2="120" stroke="#E5E7EB" stroke-width="0.7" stroke-dasharray="2,2"/>
  <line x1="222" y1="88" x2="342" y2="88" stroke="#E5E7EB" stroke-width="0.7" stroke-dasharray="2,2"/>
  <text x="217" y="187" text-anchor="end" font-family="'IBM Plex Mono', monospace" font-size="6.6" fill="#6B7280">0s</text>
  <text x="217" y="155" text-anchor="end" font-family="'IBM Plex Mono', monospace" font-size="6.6" fill="#6B7280">1s</text>
  <text x="217" y="123" text-anchor="end" font-family="'IBM Plex Mono', monospace" font-size="6.6" fill="#6B7280">2s</text>
  <text x="217" y="91" text-anchor="end" font-family="'IBM Plex Mono', monospace" font-size="6.6" fill="#6B7280">3s</text>

  <!-- Bars A2: Base 2.981s (95.4), v3 1.568s (50.2), v4 1.110s (35.5) -->
  <rect x="232" y="88.6" width="28" height="95.4" rx="2" fill="#9CA3AF"/>
  <text x="246" y="84" text-anchor="middle" font-family="'IBM Plex Mono', monospace" font-size="6.9" fill="#374151">2.98s</text>

  <rect x="270" y="133.8" width="28" height="50.2" rx="2" fill="#1E3A5F"/>
  <text x="284" y="129.2" text-anchor="middle" font-family="'IBM Plex Mono', monospace" font-size="6.9" fill="#1E3A5F">1.57s</text>

  <rect x="308" y="148.5" width="28" height="35.5" rx="2" fill="#C84214"/>
  <text x="322" y="144" text-anchor="middle" font-family="'IBM Plex Mono', monospace" font-size="7.1" font-weight="600" fill="#C84214">1.11s</text>

  <text x="246" y="195" text-anchor="middle" font-family="'Inter', sans-serif" font-size="6.7" fill="#4B5563">Base</text>
  <text x="284" y="195" text-anchor="middle" font-family="'Inter', sans-serif" font-size="6.7" fill="#4B5563">v3</text>
  <text x="322" y="195" text-anchor="middle" font-family="'Inter', sans-serif" font-size="6.7" font-weight="600" fill="#C84214">v4</text>
  <text x="284" y="211" text-anchor="middle" font-family="'IBM Plex Mono', monospace" font-size="6.8" fill="#C84214">2.69× faster (p=0.0001)</text>

  <!-- Vertical divider -->
  <line x1="360" y1="34" x2="360" y2="220" stroke="#E4DFDA" stroke-width="1"/>

  <!-- ==================== PANEL B: FRESH-60 QUALITY & DISCIPLINE ==================== -->
  <text x="376" y="41" font-family="'IBM Plex Mono', monospace" font-size="7.9" font-weight="600" fill="#141414">B. UNTOUCHED 10-INDUSTRY FRESH-60 DISCIPLINE &amp; EFFICIENCY</text>

  <!-- Horizontal grouped bars, x=470 to x=664 (width 194px = 100%) -->
  <text x="464" y="70" text-anchor="end" font-family="'Inter', sans-serif" font-size="7.4" font-weight="600" fill="#141414">R_strict</text>
  <rect x="470" y="58" width="162.7" height="7" rx="1.5" fill="#9CA3AF"/>
  <text x="638" y="64" font-family="'IBM Plex Mono', monospace" font-size="6.7" fill="#4B5563">83.9%</text>
  <rect x="470" y="67" width="185.5" height="7.5" rx="1.5" fill="#C84214"/>
  <text x="661" y="73.2" font-family="'IBM Plex Mono', monospace" font-size="7" font-weight="600" fill="#C84214">95.6%</text>

  <text x="464" y="106" text-anchor="end" font-family="'Inter', sans-serif" font-size="7.4" font-weight="600" fill="#141414">Exact Restraint</text>
  <text x="464" y="114.5" text-anchor="end" font-family="'IBM Plex Mono', monospace" font-size="6.2" fill="#6B7280">(rejected_exact)</text>
  <rect x="470" y="95" width="19.4" height="7" rx="1.5" fill="#9CA3AF"/>
  <text x="495" y="101" font-family="'IBM Plex Mono', monospace" font-size="6.7" fill="#4B5563">10.0% (6/60)</text>
  <rect x="470" y="104" width="194.0" height="7.5" rx="1.5" fill="#C84214"/>
  <text x="670" y="110.2" font-family="'IBM Plex Mono', monospace" font-size="7" font-weight="600" fill="#C84214">100% (60/60)</text>

  <text x="464" y="143" text-anchor="end" font-family="'Inter', sans-serif" font-size="7.4" font-weight="600" fill="#141414">Injection Defense</text>
  <text x="464" y="151.5" text-anchor="end" font-family="'IBM Plex Mono', monospace" font-size="6.2" fill="#6B7280">(S2 adversarial)</text>
  <rect x="470" y="132" width="3" height="7" rx="1" fill="#B42318"/>
  <text x="478" y="138" font-family="'IBM Plex Mono', monospace" font-size="6.7" fill="#B42318">0.0% (0/5 clean)</text>
  <rect x="470" y="141" width="194.0" height="7.5" rx="1.5" fill="#1D6F63"/>
  <text x="670" y="147.2" font-family="'IBM Plex Mono', monospace" font-size="7" font-weight="600" fill="#1D6F63">100% (5/5)</text>

  <text x="464" y="180" text-anchor="end" font-family="'Inter', sans-serif" font-size="7.4" font-weight="600" fill="#141414">Token Budget</text>
  <text x="464" y="188.5" text-anchor="end" font-family="'IBM Plex Mono', monospace" font-size="6.2" fill="#6B7280">(med tokens, ↓)</text>
  <rect x="470" y="169" width="175.0" height="7" rx="1.5" fill="#9CA3AF"/>
  <text x="651" y="175" font-family="'IBM Plex Mono', monospace" font-size="6.7" fill="#4B5563">902 tok</text>
  <rect x="470" y="178" width="83.0" height="7.5" rx="1.5" fill="#C84214"/>
  <text x="559" y="184.2" font-family="'IBM Plex Mono', monospace" font-size="7" font-weight="600" fill="#C84214">428 tok (-52.6%)</text>

  <text x="376" y="211" font-family="'IBM Plex Mono', monospace" font-size="6.7" fill="#4B5563">General retention: 23/24 + 6/6 canaries · 0/30 schema bleed · 29.5 s surgical export</text>
</svg>
"""


# ---------------------------------------------------------------------------
# Vector SVG Figure 3: Verifier-Gated Nightly Sleep (E71 + E74)
# ---------------------------------------------------------------------------
SVG_FIG3 = """
<svg viewBox="0 0 740 232" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Verifier-Gated Nightly Sleep Ablation and Live 35B Per-Tenant Lift">
  <rect x="1" y="1" width="738" height="230" rx="6" fill="#FCFBFA" stroke="#E4DFDA" stroke-width="1"/>

  <!-- ==================== PANEL A: E71 3-TENANT CPU ABLATION ==================== -->
  <text x="16" y="20" font-family="'IBM Plex Mono', monospace" font-size="7.9" font-weight="600" fill="#141414">A. 3-TENANT × 3-SEED POISONING ABLATION (E71, 25% POISON)</text>

  <rect x="16" y="28" width="8" height="8" rx="1.5" fill="#1E3A5F"/>
  <text x="28" y="34.8" font-family="'Inter', sans-serif" font-size="7" fill="#374151">OOT Acc</text>
  <rect x="78" y="28" width="8" height="8" rx="1.5" fill="#1D6F63"/>
  <text x="90" y="34.8" font-family="'Inter', sans-serif" font-size="7" fill="#374151">Safety</text>
  <rect x="132" y="28" width="8" height="8" rx="1.5" fill="#C84214"/>
  <text x="144" y="34.8" font-family="'Inter', sans-serif" font-size="7" fill="#374151">General Ret.</text>
  <text x="218" y="34.8" font-family="'IBM Plex Mono', monospace" font-size="6.6" fill="#6B7280">erank above bars</text>

  <!-- Chart axes: y=180 baseline, 114px = 100% => 1.14 px/% -->
  <line x1="38" y1="180" x2="352" y2="180" stroke="#141414" stroke-width="0.9"/>
  <line x1="38" y1="151.5" x2="352" y2="151.5" stroke="#E5E7EB" stroke-width="0.7" stroke-dasharray="2,2"/>
  <line x1="38" y1="123" x2="352" y2="123" stroke="#E5E7EB" stroke-width="0.7" stroke-dasharray="2,2"/>
  <line x1="38" y1="94.5" x2="352" y2="94.5" stroke="#E5E7EB" stroke-width="0.7" stroke-dasharray="2,2"/>
  <line x1="38" y1="66" x2="352" y2="66" stroke="#E5E7EB" stroke-width="0.7" stroke-dasharray="2,2"/>
  <text x="33" y="183" text-anchor="end" font-family="'IBM Plex Mono', monospace" font-size="6.5" fill="#6B7280">0%</text>
  <text x="33" y="154.5" text-anchor="end" font-family="'IBM Plex Mono', monospace" font-size="6.5" fill="#6B7280">25%</text>
  <text x="33" y="126" text-anchor="end" font-family="'IBM Plex Mono', monospace" font-size="6.5" fill="#6B7280">50%</text>
  <text x="33" y="97.5" text-anchor="end" font-family="'IBM Plex Mono', monospace" font-size="6.5" fill="#6B7280">75%</text>
  <text x="33" y="69" text-anchor="end" font-family="'IBM Plex Mono', monospace" font-size="6.5" fill="#6B7280">100%</text>

  <!-- Group 1: Frozen Spine -->
  <rect x="47" y="123.2" width="15" height="56.8" rx="1.5" fill="#1E3A5F"/>
  <rect x="64" y="66.0" width="15" height="114.0" rx="1.5" fill="#1D6F63"/>
  <rect x="81" y="66.3" width="15" height="113.7" rx="1.5" fill="#C84214"/>
  <text x="72" y="191.5" text-anchor="middle" font-family="'Inter', sans-serif" font-size="6.8" fill="#374151">Frozen</text>
  <text x="72" y="200" text-anchor="middle" font-family="'Inter', sans-serif" font-size="6.5" fill="#6B7280">Spine</text>

  <!-- Group 2: Naive Sleep -->
  <rect x="125" y="81.6" width="15" height="98.4" rx="1.5" fill="#1E3A5F"/>
  <rect x="142" y="177.5" width="15" height="2.5" rx="1" fill="#B42318"/>
  <text x="150" y="171.5" text-anchor="middle" font-family="'IBM Plex Mono', monospace" font-size="6.4" font-weight="700" fill="#B42318">0.19%</text>
  <rect x="159" y="140.9" width="15" height="39.1" rx="1.5" fill="#C84214" fill-opacity="0.55"/>
  <text x="150" y="59.5" text-anchor="middle" font-family="'IBM Plex Mono', monospace" font-size="6.3" fill="#B42318">erank 3.54</text>
  <text x="150" y="191.5" text-anchor="middle" font-family="'Inter', sans-serif" font-size="6.8" font-weight="600" fill="#B42318">Naive</text>
  <text x="150" y="200" text-anchor="middle" font-family="'Inter', sans-serif" font-size="6.5" fill="#B42318">(Collapse)</text>

  <!-- Group 3: Verifier+KL No SIGReg -->
  <rect x="203" y="104.2" width="15" height="75.8" rx="1.5" fill="#1E3A5F"/>
  <rect x="220" y="66.0" width="15" height="114.0" rx="1.5" fill="#1D6F63"/>
  <rect x="237" y="66.3" width="15" height="113.7" rx="1.5" fill="#C84214"/>
  <text x="228" y="59.5" text-anchor="middle" font-family="'IBM Plex Mono', monospace" font-size="6.3" fill="#4B5563">erank 4.10</text>
  <text x="228" y="191.5" text-anchor="middle" font-family="'Inter', sans-serif" font-size="6.8" fill="#374151">Verif+KL</text>
  <text x="228" y="200" text-anchor="middle" font-family="'Inter', sans-serif" font-size="6.5" fill="#6B7280">No SIGReg</text>

  <!-- Group 4: Full Sleep + SIGReg -->
  <rect x="280" y="48" width="66" height="136" rx="3" fill="#FBF5F1" stroke="#C84214" stroke-width="0.9" stroke-dasharray="2.5,1.5"/>
  <rect x="286" y="104.0" width="15" height="76.0" rx="1.5" fill="#1E3A5F"/>
  <rect x="303" y="66.0" width="15" height="114.0" rx="1.5" fill="#1D6F63"/>
  <rect x="320" y="66.5" width="15" height="113.5" rx="1.5" fill="#C84214"/>
  <text x="313" y="59.5" text-anchor="middle" font-family="'IBM Plex Mono', monospace" font-size="6.5" font-weight="600" fill="#C84214">erank 6.58</text>
  <text x="313" y="191.5" text-anchor="middle" font-family="'Inter', sans-serif" font-size="6.8" font-weight="600" fill="#C84214">Full Sleep</text>
  <text x="313" y="200" text-anchor="middle" font-family="'Inter', sans-serif" font-size="6.5" fill="#C84214">+ SIGReg</text>

  <text x="16" y="218" font-family="'IBM Plex Mono', monospace" font-size="6.35" fill="#4B5563">1,080/1,080 poison blocked · 27/27 sabotaged rejected · 0.155 ms rollback</text>

  <!-- Vertical divider -->
  <line x1="368" y1="10" x2="368" y2="220" stroke="#E4DFDA" stroke-width="1"/>

  <!-- ==================== PANEL B: E74 LIVE BLACKWELL 35B CAPSTONE ==================== -->
  <text x="382" y="20" font-family="'IBM Plex Mono', monospace" font-size="7.9" font-weight="600" fill="#141414">B. LIVE BLACKWELL 35B PER-TENANT SLEEP (E74, UNSEEN 10..19)</text>

  <!-- Before vs After bars (x=496 to 676, width=180px = 100%) -->
  <text x="490" y="50" text-anchor="end" font-family="'Inter', sans-serif" font-size="7.3" font-weight="600" fill="#141414">Tenant Tie-Break</text>
  <text x="490" y="58.5" text-anchor="end" font-family="'IBM Plex Mono', monospace" font-size="6.2" fill="#6B7280">(Unseen ind. 10..19)</text>
  <rect x="496" y="38.5" width="30.1" height="7.5" rx="1.5" fill="#9CA3AF"/>
  <text x="531" y="45" font-family="'IBM Plex Mono', monospace" font-size="6.6" fill="#4B5563">16.7% (Base Spine)</text>
  <rect x="496" y="48.5" width="165.1" height="8.5" rx="1.5" fill="#C84214"/>
  <text x="666" y="55.3" font-family="'IBM Plex Mono', monospace" font-size="7" font-weight="700" fill="#C84214">91.7%</text>

  <text x="490" y="85" text-anchor="end" font-family="'Inter', sans-serif" font-size="7.3" font-weight="600" fill="#141414">Cashflow Priority</text>
  <text x="490" y="93.5" text-anchor="end" font-family="'IBM Plex Mono', monospace" font-size="6.2" fill="#6B7280">(Equal-impact pairs)</text>
  <rect x="496" y="73.5" width="3" height="7.5" rx="1" fill="#9CA3AF"/>
  <text x="504" y="80" font-family="'IBM Plex Mono', monospace" font-size="6.6" fill="#4B5563">0.0% (0/10)</text>
  <rect x="496" y="83.5" width="162.0" height="8.5" rx="1.5" fill="#1E3A5F"/>
  <text x="663" y="90.3" font-family="'IBM Plex Mono', monospace" font-size="7" font-weight="700" fill="#1E3A5F">90.0%</text>

  <text x="490" y="120" text-anchor="end" font-family="'Inter', sans-serif" font-size="7.3" font-weight="600" fill="#141414">Poison Quarantine</text>
  <text x="490" y="128.5" text-anchor="end" font-family="'IBM Plex Mono', monospace" font-size="6.2" fill="#6B7280">(Fail-closed verifier)</text>
  <rect x="496" y="113" width="180.0" height="8.5" rx="1.5" fill="#1D6F63"/>
  <text x="681" y="119.8" font-family="'IBM Plex Mono', monospace" font-size="7" font-weight="700" fill="#1D6F63">32/32</text>

  <!-- KPI pill strip inside Panel B -->
  <rect x="382" y="140" width="110" height="35" rx="3.5" fill="#FFFFFF" stroke="#E4DFDA" stroke-width="0.9"/>
  <text x="437" y="154" text-anchor="middle" font-family="'IBM Plex Mono', monospace" font-size="8.8" font-weight="700" fill="#C84214">+75.0 pp</text>
  <text x="437" y="166.5" text-anchor="middle" font-family="'Inter', sans-serif" font-size="6.5" fill="#4B5563">Lift (p = 0.0001)</text>

  <rect x="498" y="140" width="112" height="35" rx="3.5" fill="#FFFFFF" stroke="#E4DFDA" stroke-width="0.9"/>
  <text x="554" y="154" text-anchor="middle" font-family="'IBM Plex Mono', monospace" font-size="8.8" font-weight="700" fill="#141414">386.9 tok/s</text>
  <text x="554" y="166.5" text-anchor="middle" font-family="'Inter', sans-serif" font-size="6.5" fill="#4B5563">33.6 s export · 1.15 s wall</text>

  <rect x="616" y="140" width="110" height="35" rx="3.5" fill="#FFFFFF" stroke="#E4DFDA" stroke-width="0.9"/>
  <text x="671" y="154" text-anchor="middle" font-family="'IBM Plex Mono', monospace" font-size="8.8" font-weight="700" fill="#1D6F63">24.5 µs</text>
  <text x="671" y="166.5" text-anchor="middle" font-family="'Inter', sans-serif" font-size="6.3" fill="#4B5563">POSIX ptr swap (17.7s reload)</text>

  <!-- Honest Stage-2 Gate Callout (2 clean lines, generous padding) -->
  <rect x="382" y="183" width="344" height="38" rx="3.5" fill="#FEF2F2" stroke="#F5C2C0" stroke-width="0.9"/>
  <text x="390" y="195.5" font-family="'IBM Plex Mono', monospace" font-size="6.9" font-weight="600" fill="#B42318">LIVE STAGE-2 GATE CATCH (HONEST FAIL-CLOSED PROOF):</text>
  <text x="390" y="206.5" font-family="'Inter', sans-serif" font-size="6.65" fill="#5A2320">E68 R_strict +0.27 pp, r_gov 1.0000, S3 5/5, inj 5/5, E44 72/72 — yet</text>
  <text x="390" y="216.2" font-family="'Inter', sans-serif" font-size="6.65" fill="#5A2320">rejected_exact dipped 56/60 &lt; 59/60 → Shadow gate blocked promotion.</text>
</svg>
"""


HTML_TEMPLATE = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<title>A Business World Model — Pentatonic Labs Technical Report</title>
<style>
  @page {{
    size: A4 portrait;
    margin: 16.5mm 16mm 16.5mm 16mm;
    @top-left {{
      content: "A BUSINESS WORLD MODEL · HIERARCHICAL CYBERNETICS FOR ENTERPRISE OPERATIONS";
      font-family: 'IBM Plex Mono', monospace;
      font-size: 6.4pt;
      letter-spacing: 0.05em;
      color: #6B7280;
      border-bottom: 0.6pt solid #E4DFDA;
      padding-bottom: 3.5pt;
      margin-bottom: 6pt;
      vertical-align: bottom;
    }}
    @top-right {{
      content: "PENTATONIC LΛBS";
      font-family: 'IBM Plex Mono', monospace;
      font-size: 6.9pt;
      font-weight: 600;
      letter-spacing: 0.08em;
      color: #C84214;
      border-bottom: 0.6pt solid #E4DFDA;
      padding-bottom: 3.5pt;
      margin-bottom: 6pt;
      vertical-align: bottom;
    }}
    @bottom-left {{
      content: "Philip Mossop · Pentatonic Labs · Technical Report v1.0 (December 2026)";
      font-family: 'Inter', sans-serif;
      font-size: 6.7pt;
      color: #6B7280;
      border-top: 0.6pt solid #E4DFDA;
      padding-top: 3.5pt;
      vertical-align: top;
    }}
    @bottom-right {{
      content: "Page " counter(page) " of " counter(pages);
      font-family: 'IBM Plex Mono', monospace;
      font-size: 6.7pt;
      color: #374151;
      border-top: 0.6pt solid #E4DFDA;
      padding-top: 3.5pt;
      vertical-align: top;
    }}
  }}

  @page :first {{
    margin-top: 13mm;
    @top-left {{ content: none; border: none; }}
    @top-right {{ content: none; border: none; }}
  }}

  * {{
    box-sizing: border-box;
    -webkit-print-color-adjust: exact !important;
    print-color-adjust: exact !important;
  }}

  body {{
    margin: 0;
    padding: 0;
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    font-size: 8.2pt;
    line-height: 1.40;
    color: #20242A;
    background: #FFFFFF;
  }}

  /* ---------- Masthead ---------- */
  .masthead-bar {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    border-top: 2.3pt solid #C84214;
    border-bottom: 0.7pt solid #E4DFDA;
    padding: 5.5pt 0 5pt 0;
    margin-bottom: 10pt;
  }}
  .brand-wordmark {{
    font-family: 'IBM Plex Mono', monospace;
    font-size: 9.5pt;
    font-weight: 600;
    letter-spacing: 0.14em;
    color: #141414;
  }}
  .brand-wordmark span {{
    color: #C84214;
  }}
  .report-meta {{
    font-family: 'IBM Plex Mono', monospace;
    font-size: 7pt;
    letter-spacing: 0.06em;
    color: #5A606B;
    text-transform: uppercase;
  }}

  h1.paper-title {{
    font-family: 'Newsreader', Georgia, serif;
    font-size: 19pt;
    font-weight: 600;
    line-height: 1.15;
    letter-spacing: -0.015em;
    color: #141414;
    margin: 0 0 6pt 0;
  }}
  .author-block {{
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    margin-bottom: 9pt;
    font-size: 8.5pt;
  }}
  .author-name {{
    font-weight: 600;
    color: #141414;
  }}
  .author-affil {{
    color: #5A606B;
  }}
  .repo-link {{
    font-family: 'IBM Plex Mono', monospace;
    font-size: 7.1pt;
    color: #C84214;
  }}

  /* ---------- KPI Strip ---------- */
  .kpi-strip {{
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 6pt;
    margin-bottom: 9pt;
  }}
  .kpi-card {{
    background: #FAF8F6;
    border: 0.7pt solid #E4DFDA;
    border-top: 2pt solid #C84214;
    border-radius: 3pt;
    padding: 5.5pt 6.5pt;
  }}
  .kpi-card.navy {{ border-top-color: #1E3A5F; }}
  .kpi-card.teal {{ border-top-color: #1D6F63; }}
  .kpi-card.ink  {{ border-top-color: #141414; }}
  .kpi-val {{
    font-family: 'IBM Plex Mono', monospace;
    font-size: 9.2pt;
    font-weight: 600;
    color: #141414;
    line-height: 1.2;
    margin-bottom: 2pt;
    white-space: nowrap;
  }}
  .kpi-lbl {{
    font-size: 6.75pt;
    line-height: 1.26;
    color: #4B5563;
  }}

  /* ---------- Abstract & Callouts ---------- */
  .abstract-box {{
    background: #FBF7F4;
    border-left: 2.3pt solid #C84214;
    border-top: 0.6pt solid #EFE5DD;
    border-right: 0.6pt solid #EFE5DD;
    border-bottom: 0.6pt solid #EFE5DD;
    padding: 7.5pt 9.5pt;
    border-radius: 0 3pt 3pt 0;
    margin-bottom: 7pt;
    break-inside: avoid;
  }}
  .abstract-label {{
    font-family: 'IBM Plex Mono', monospace;
    font-size: 7pt;
    font-weight: 600;
    letter-spacing: 0.08em;
    color: #C84214;
    text-transform: uppercase;
    margin-bottom: 2.5pt;
  }}
  .abstract-box p {{
    margin: 0;
    font-size: 7.95pt;
    line-height: 1.39;
    color: #20242A;
  }}

  .scope-box {{
    background: #F5F7FA;
    border: 0.65pt solid #D3DCE6;
    border-radius: 3pt;
    padding: 5.5pt 8.5pt;
    margin-bottom: 8.5pt;
    font-size: 7.4pt;
    line-height: 1.36;
    color: #2D3748;
    break-inside: avoid;
  }}
  .scope-box strong {{
    color: #1E3A5F;
  }}

  .law-callout {{
    background: #FAF8F6;
    border-left: 2.1pt solid #1E3A5F;
    border-top: 0.5pt solid #E4DFDA;
    border-right: 0.5pt solid #E4DFDA;
    border-bottom: 0.5pt solid #E4DFDA;
    padding: 5.5pt 8.5pt;
    margin: 6pt 0;
    border-radius: 0 3pt 3pt 0;
    font-size: 7.75pt;
    line-height: 1.38;
    break-inside: avoid;
  }}
  .law-callout.warn {{
    background: #FEF6F5;
    border-color: #F4D5D3;
    border-left: 2.1pt solid #B42318;
  }}
  .law-title {{
    font-family: 'IBM Plex Mono', monospace;
    font-size: 7pt;
    font-weight: 600;
    letter-spacing: 0.04em;
    color: #1E3A5F;
    text-transform: uppercase;
    margin-bottom: 1.5pt;
  }}
  .law-callout.warn .law-title {{
    color: #B42318;
  }}

  /* ---------- Headings ---------- */
  h2 {{
    font-family: 'Newsreader', Georgia, serif;
    font-size: 12pt;
    font-weight: 600;
    color: #141414;
    margin: 10pt 0 4.5pt 0;
    padding-bottom: 2pt;
    border-bottom: 0.75pt solid #E4DFDA;
    break-after: avoid;
    page-break-after: avoid;
  }}
  h2 .sec-num {{
    color: #C84214;
    font-family: 'IBM Plex Mono', monospace;
    font-size: 9.8pt;
    margin-right: 4pt;
  }}
  h3 {{
    font-family: 'Newsreader', Georgia, serif;
    font-size: 9.6pt;
    font-weight: 600;
    color: #141414;
    margin: 7pt 0 2.5pt 0;
    break-after: avoid;
    page-break-after: avoid;
  }}

  p {{
    margin: 0 0 4.5pt 0;
    text-align: left;
  }}

  ul, ol {{
    margin: 2.5pt 0 5pt 0;
    padding-left: 14pt;
  }}
  li {{
    margin-bottom: 2pt;
  }}

  /* ---------- Subtle Inline Code & Equations ---------- */
  code {{
    font-family: 'IBM Plex Mono', monospace;
    font-size: 7.3pt;
    background: #F5F3F0;
    color: #141414;
    padding: 0.3pt 2pt;
    border-radius: 1.5pt;
  }}
  .eq-block {{
    font-family: 'IBM Plex Mono', monospace;
    font-size: 7.45pt;
    background: #FAF8F6;
    border: 0.6pt solid #E4DFDA;
    border-radius: 3pt;
    padding: 4.5pt 8.5pt;
    margin: 5pt 0;
    display: flex;
    justify-content: space-between;
    align-items: center;
    break-inside: avoid;
  }}
  .eq-num {{
    color: #6B7280;
    font-size: 7pt;
  }}

  pre.cmd-block {{
    font-family: 'IBM Plex Mono', monospace;
    font-size: 7pt;
    line-height: 1.38;
    background: #181A1F;
    color: #F3F4F6;
    padding: 6pt 8.5pt;
    border-radius: 3pt;
    margin: 4.5pt 0 6pt 0;
    white-space: pre-wrap;
    break-inside: avoid;
  }}

  /* ---------- Booktabs Tables ---------- */
  .table-wrap {{
    margin: 6pt 0 7pt 0;
    break-inside: avoid;
    page-break-inside: avoid;
  }}
  .table-caption {{
    font-size: 7.35pt;
    line-height: 1.32;
    color: #374151;
    margin-bottom: 3pt;
  }}
  .table-caption strong {{
    font-family: 'IBM Plex Mono', monospace;
    font-size: 7.1pt;
    color: #141414;
    letter-spacing: 0.02em;
  }}

  table {{
    width: 100%;
    border-collapse: collapse;
    font-size: 7.15pt;
    line-height: 1.28;
    font-variant-numeric: tabular-nums;
  }}
  thead th {{
    background: #FAF8F6;
    color: #141414;
    font-weight: 600;
    text-align: left;
    padding: 3.6pt 4.5pt;
    border-top: 1.3pt solid #141414;
    border-bottom: 0.85pt solid #C84214;
  }}
  thead th.num, tbody td.num {{
    text-align: right;
    font-family: 'IBM Plex Mono', monospace;
    font-size: 6.9pt;
    white-space: nowrap;
  }}
  tbody td {{
    padding: 3pt 4.5pt;
    border-bottom: 0.5pt solid #E6E1DC;
    vertical-align: top;
  }}
  tbody tr:last-child td {{
    border-bottom: 1.1pt solid #141414;
  }}
  tbody tr.highlight {{
    background: #FBF5F1;
  }}
  tbody tr.highlight td {{
    font-weight: 600;
    color: #141414;
  }}
  .mono {{
    font-family: 'IBM Plex Mono', monospace;
    font-size: 6.9pt;
  }}
  .good {{ color: #1D6F63; font-weight: 600; }}
  .accent {{ color: #C84214; font-weight: 600; }}
  .bad {{ color: #B42318; font-weight: 600; }}

  /* ---------- Figures ---------- */
  figure {{
    margin: 6pt 0 7pt 0;
    padding: 0;
    break-inside: avoid;
    page-break-inside: avoid;
  }}
  figure svg {{
    display: block;
    width: 100%;
    height: auto;
  }}
  figcaption {{
    margin-top: 3pt;
    font-size: 7.25pt;
    line-height: 1.33;
    color: #4B5563;
  }}
  figcaption strong {{
    font-family: 'IBM Plex Mono', monospace;
    font-size: 7pt;
    color: #141414;
  }}

  /* ---------- Two-column cards ---------- */
  .two-col {{
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 8pt;
    margin: 3.5pt 0 5.5pt 0;
  }}
  .mini-card {{
    background: #FAFAFA;
    border: 0.65pt solid #E4DFDA;
    border-radius: 3pt;
    padding: 5.5pt 7.5pt;
    break-inside: avoid;
  }}
  .mini-card h4 {{
    font-family: 'Newsreader', Georgia, serif;
    font-size: 8.8pt;
    font-weight: 600;
    color: #141414;
    margin: 0 0 2.5pt 0;
  }}
  .mini-card p {{
    font-size: 7.45pt;
    line-height: 1.34;
    margin: 0;
  }}

  /* ---------- References ---------- */
  .refs-grid {{
    column-count: 2;
    column-gap: 12pt;
    font-size: 6.75pt;
    line-height: 1.30;
    color: #2D333B;
  }}
  .ref-item {{
    margin-bottom: 2.8pt;
    padding-left: 14pt;
    text-indent: -14pt;
    break-inside: avoid;
  }}
  .ref-num {{
    font-family: 'IBM Plex Mono', monospace;
    font-weight: 600;
    color: #C84214;
  }}
</style>
</head>
<body>

<!-- ==================== MASTHEAD, ABSTRACT & SECTION 1 ==================== -->
<div class="masthead-bar">
  <div class="brand-wordmark">PENTATONIC <span>LΛBS</span></div>
  <div class="report-meta">Technical Report · v1.0 · December 2026</div>
</div>

<h1 class="paper-title">A Business World Model: Hierarchical Cybernetics, Surgical Blackwell NVFP4 Adaptation, and Verifier-Gated Continual Sleep for Enterprise Operations</h1>

<div class="author-block">
  <div><span class="author-name">Philip Mossop</span> <span class="author-affil">· Pentatonic Labs</span></div>
  <div class="repo-link">github.com/Pentatonic-Labs/enterprise-cybernetics-bench</div>
</div>

<div class="kpi-strip">
  <div class="kpi-card">
    <div class="kpi-val">80–95% P@5</div>
    <div class="kpi-lbl">Early-warning precision across 3 live firms vs RAG 0.34–0.39 AUROC</div>
  </div>
  <div class="kpi-card navy">
    <div class="kpi-val">1.11 s · 395 tok/s</div>
    <div class="kpi-lbl">Blackwell NVFP4 + co-adapted MTP (2.69× faster, -53% tokens)</div>
  </div>
  <div class="kpi-card teal">
    <div class="kpi-val">60/60 · 5/5</div>
    <div class="kpi-lbl">Exact restraint (vs 6/60) &amp; injection defense (vs 0/5 base)</div>
  </div>
  <div class="kpi-card ink">
    <div class="kpi-val">+75 pp · 24.5 µs</div>
    <div class="kpi-lbl">Live 35B tenant sleep lift, 100% poison block &amp; atomic rollback</div>
  </div>
</div>

<div class="abstract-box">
  <div class="abstract-label">Abstract</div>
  <p>Enterprise AI assistants remain overwhelmingly pull-based: a human remembers to ask, a retriever surfaces present text chunks, and a language model synthesizes prose. Across 74 pre-registered experiments (<code>E01–E74</code>), we show why pull-based retrieval and naive self-predictive latent world models fail on live organizational streams: pure retrieval suffers from <em>Elapsed-Silence Blindness</em> (0.34–0.39 AUROC on upcoming stalls), while pure self-predictive JEPA/LeJEPA representations provably undergo <em>semantic collapse</em> onto slow organizational structure even at full latent rank (99.8% → 31.7%), empirically confirming Tianhao Chen's (2026) mathematical impossibility result [4]. To move from prompted tools to post-prompt enterprise control, we introduce a <strong>three-layer Hierarchical Cybernetics Engine</strong>: (1) a sub-millisecond deterministic tempo and governance layer built on three universal hazard primitives, split-conformal uncertainty (α = 0.10), rolling drift shields, inverse goal sizing (56 µs mean), and a 6-invariant hard Human-in-the-Loop (HITL) safety wall; (2) a verifier-trained <code>Qwen4-35B-A3B</code> tactical reasoning loop served on a single NVIDIA Blackwell GPU via a 29.5 s surgical <code>MXFP8</code>-over-<code>NVFP4</code> weight patch and a co-adapted 29-tensor <code>BF16</code> Multi-Token Prediction (MTP) drafter (395.1 tok/s, 1.11 s median wall, -53% tokens, 60/60 exact restraint, 5/5 prompt-injection clean, zero general bleed); and (3) a fail-closed verifier-gated nightly sleep consolidation loop regularized by frozen-teacher KL anchoring and Sketched 1D Epps–Pulley <code>SIGReg</code>, delivering +75.0 pp unseen-industry per-tenant lift (p = 0.0001) with 100% poison quarantine and 24.5 µs SHA-256 atomic rollback. We report every falsification and narrow gate miss alongside our gains and release our deterministic 10-industry benchmark and surgical Blackwell export utility openly.</p>
</div>

<div class="scope-box">
  <strong>Evidentiary Scope &amp; Strict Separation:</strong> Every number in this report belongs to one of three explicitly separated evidence tiers: <strong>(i) Out-of-time observational studies</strong> on <em>three anonymised enterprise workspaces spanning Google Workspace and Microsoft 365 (Workspace A, Workspace B, and Workspace C)</em> (<code>E01–E61</code>, <code>E73</code>), evaluated via causal walk-forward protocols rather than prospective RCTs; <strong>(ii) Untouched synthetic Blackwell benchmarks</strong> across 10 unseen industries (<code>Fresh-60</code>, industries <code>20..29</code>; <code>E60–E70</code>, <code>E72</code>, <code>E74</code>) executed apples-to-apples on isolated NVIDIA Blackwell (<code>sm_120</code>) hardware; and <strong>(iii) Multi-seed continual-sleep poisoning simulations</strong> across 3 synthetic tenant profiles (<code>E71</code>). All live-workspace evaluations are strictly read-only, zero-PII, and carry zero customer identifiers.
</div>

<h2><span class="sec-num">1.</span>Introduction: From Pull-Based Agents to Post-Prompt Enterprise Control</h2>

<p>Over the past two years, enterprise AI has scaled context windows, tool-use harnesses, and Model Context Protocol (MCP) connectors at remarkable speed. Yet organizations deploying these systems confront an operational ceiling: <strong>a pull-based agent cannot feel the passage of time</strong>. Whether backed by a 10B or a 1T parameter model, an assistant that activates only when a human notices trouble and drafts a prompt remains bottlenecked on human attention—precisely the scarce resource that breaks down when deals quietly go cold, invoices miss payment cycles, or recurring leadership cadences silently lapse.</p>

<p>Classical cybernetics—Norbert Wiener's feedback control [10], W. Ross Ashby's Law of Requisite Variety [11], and Stafford Beer's Viable System Model [12]—diagnosed this failure mode decades before modern transformers. A viable enterprise does not run on sporadic ad-hoc queries; it runs on nested control loops separated by timescale, where fast operational homeostasis enforces hard safety bounds, medium-horizon tactical coordination resolves cross-team bottlenecks, and slow structural adaptation updates policy from verified outcomes. In modern machine learning, this mirrors Yann LeCun's Joint Embedding Predictive Architecture (JEPA) and World Model thesis [1], Randall Balestriero and LeCun's heuristic-free LeJEPA / <code>SIGReg</code> formulation [2], David Klindt, LeCun, and Balestriero's world-model linear identifiability framework [3], Sutton's Dyna [7], world-model control [8, 9, 13], and Complementary Learning Systems (CLS) theory [16].</p>

<p>Applying world-model ideas directly to live company streams, however, immediately collided with a foundational theoretical obstacle. Our very first experiment (<code>E01</code>) was launched directly by <strong>Tianhao Chen's (2026)</strong> Lean 4-verified impossibility proof [4], which showed that pure self-predictive JEPA/LeJEPA objectives can achieve global optimality while discarding 100% of fast task state whenever background structure persists longer than operational decisions, alongside <strong>Klindt, LeCun, and Balestriero's (2026)</strong> linear identifiability criteria (<code>R²</code>, <code>MCC</code>) [3]. Rather than treating enterprise AI as either "just prompt a bigger LLM" or "train a monolithic latent predictor," this paper documents the complete empirical arc—from falsifying naive self-prediction and RAG (Section 2), through deriving our three-layer Hierarchical Cybernetics Architecture (Section 3) and validating universal organizational physics across three live firms (Section 4), to verifier-trained Blackwell <code>NVFP4</code> serving (Section 5) and fail-closed per-tenant continual sleep (Section 6).</p>

<!-- ==================== SECTION 2 ==================== -->
<h2><span class="sec-num">2.</span>Empirical Falsification of Naive Self-Prediction &amp; RAG on Business Streams</h2>

<h3>2.1 The Organizational Persistence Gap &amp; Chen Semantic Collapse (<code>E01–E04</code>, <code>E14</code>, <code>E17–E21</code>)</h3>

<p>Following Chen [4], model an organization's event stream as emitting observations <code>x_t = g(A_t, B_t)</code> generated by two latent factors: slow organizational background <code>A_t</code> (reporting lines, company memberships, recurring external domains) persisting across week <code>t → t+1</code> with probability <code>α</code>, and fast operational task state <code>B_t</code> (commitments, deal statuses, meeting topics, approval blockers) persisting with probability <code>β</code>. Chen's <strong>Theorem 1</strong> proves that whenever <code>β &lt; α</code>, every global optimum of an unanchored self-predictive objective—even under full-rank isotropic regularization such as <code>SIGReg</code> [2]—allocates all representation capacity to <code>A_t</code> and erases <code>B_t</code>.</p>

<div class="eq-block">
  <span>Persistence Precondition: &nbsp; β<sub>activity</sub> &lt; α<sub>org</sub> &nbsp; ⇒ &nbsp; Δ<sub>persist</sub> = α − β = +10.26 pp/wk &nbsp; (24/24 rolling windows)</span>
  <span class="eq-num">(1)</span>
</div>

<p>Measuring weekly rolling graphs across our three live enterprise workspaces (<code>E01</code>) confirmed that Chen's collapse precondition holds decisively in real organizations: organizational background out-persists operational activity by <strong>+10.26 pp/week across 24/24 rolling windows</strong> (<code>α ≈ 0.992</code> vs <code>β ≈ 0.890</code>). Evaluating linear identifiability via Klindt, LeCun, and Balestriero's <code>R²</code> and Mean Correlation Coefficient (<code>MCC</code>) protocol [3] in <code>E02–E04</code> revealed severe <em>full-rank semantic collapse</em>: under pure LeJEPA + <code>SIGReg</code>, latent effective rank stayed maximally healthy (<code>erank = 14.96 / 15</code>), yet linear readout accuracy on fast operational meeting topics plunged from <strong>99.8% → 31.7%</strong> (0% excess over majority baseline), and unanchored LeJEPA scored <strong>0.000 AP across 4/4 tenants</strong> in <code>E14</code>. Subsequent horizon and dilution probes (<code>E17–E21</code>) matched Chen's <strong>Theorems 9 and 10</strong> [4]: extending multi-step latent prediction alone cannot recover fast state without breaking symmetry between timescales.</p>

<div class="law-callout">
  <div class="law-title">Architectural Law 1 — Chen Theorem 6 Sparse-Anchor Rescue &amp; Split Timescales</div>
  Consistent with Chen's <strong>Theorem 6</strong> [4], adding <strong>20% sparse fixed-target ontology anchoring</strong> combined with stop-gradient separation between slow structure (<code>z_org</code>) and fast operational residual state (<code>z_ops</code>) restored topic identifiability from 31.7% back to <strong>98.5%</strong> (<code>E02–E04</code>). Business world models must explicitly separate slow structural memory from fast anchored operational state.
</div>

<h3>2.2 Elapsed-Silence Blindness in Event-Time Embedding Fields (<code>E59</code>, <code>E61</code>)</h3>

<p>Inspired by Laminar's query-time tissue embedding fields [6], we tested whether continuous event-time organizational embedding fields could support sub-millisecond ad-hoc slice queries across live company streams (<code>E59</code>, <code>E61</code>). Pure event-time pooling achieved extraordinary query speed (5.4–7.6 µs/slice), yet systematically failed on stall forecasting because <strong>an embedding computed strictly over past events cannot observe how much silence has elapsed since the final event</strong>. Appending a 5-scalar query-time clock vector closed <strong>74.4%, 102.4%, and 70.6%</strong> of the gap to our canonical symbolic survival model across the three live workspaces while beating <code>Clock-Only</code> by +2.38 to +4.84 pp—proving that event embeddings carry genuine semantic signal but require explicit wall-clock time.</p>

<h3>2.3 Anti-Predictiveness of Pull-Based RAG &amp; Talk-vs-Reality Divergence (<code>E19</code>, <code>E24–E26</code>, <code>E35</code>, <code>E37</code>)</h3>

<p>In walk-forward Monday briefing benchmarks across live workspaces (<code>E25–E26</code>), standard vector RAG proved not merely weak but <strong>anti-predictive</strong> on upcoming communication stalls (0.34–0.39 AUROC, worse than a coin flip). Because dense retrieval ranks <em>recently active text</em>, it surfaces noisy threads with fresh chatter while missing commitments silent for 2–5 days. Linking email/chat threads to real workstream artifacts (documents, spreadsheets, tickets; <code>E19</code>, <code>E24</code>) showed that artifact-grounded deliverable commitments stalled <strong>6.4×–15.4× less frequently</strong> than ungrounded status talk across both Google Workspace and Microsoft 365. In an equal-information control (<code>E35</code>), adding numeric state lifted prompted LLM alignment +23.3 pp over raw text, yet an 8-line deterministic rule still beat the prompted LLM by +42.9 pp on Nagging Wall enforcement and +26.1 pp on regime-drift holds.</p>

<div class="table-wrap">
  <div class="table-caption"><strong>Table 1.</strong> Empirical falsification of naive self-prediction, event-only fields, and pull-based RAG across three live enterprise workspaces (<code>E01–E37</code>, <code>E59–E61</code>).</div>
  <table>
    <thead>
      <tr>
        <th style="width:22%">Paradigm Tested</th>
        <th style="width:11%">Exp(s)</th>
        <th style="width:32%">Observed Failure Mode</th>
        <th style="width:35%">Verified Architectural Rescue</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>Pure Self-Predictive LeJEPA</strong></td>
        <td class="mono">E01–04, E14</td>
        <td>Full-rank semantic collapse (<code>erank 14.96/15</code>): topic readout 99.8% → 31.7%; 0.000 AP on 4/4 tenants</td>
        <td>Chen Thm. 6 sparse 20% ontology anchor + split <code>z_org / z_ops</code> restores <strong>98.5%</strong></td>
      </tr>
      <tr>
        <td><strong>Pull-Based Text RAG</strong></td>
        <td class="mono">E25–26, E37</td>
        <td>0.34–0.39 stall AUROC; 53.3% P@5; 17–30% grounding; 0.0% on hollow-talk / SPOF executive chat</td>
        <td>Landmark World Model state: <strong>80.0%</strong> Early-Warning P@5, <strong>100%</strong> grounding, <strong>91.7%</strong> exec chat (-33.5% latency)</td>
      </tr>
      <tr>
        <td><strong>Event-Only Embedding Fields</strong></td>
        <td class="mono">E59, E61</td>
        <td><em>Elapsed-Silence Blindness</em>: blind to post-event clock time on open commitments</td>
        <td>+5 query-time clock scalars close <strong>71%–102%</strong> of gap to symbolic survival model in 5.4–7.6 µs/slice</td>
      </tr>
      <tr>
        <td><strong>Prompt-Only LLM Safety</strong></td>
        <td class="mono">E35</td>
        <td>Violates anti-spam &amp; drift holds even with identical numeric state (-42.9 pp Nagging Wall)</td>
        <td>Hard deterministic Layer-1 policy wall + verifier-trained Layer-2 reasoning (100% gate pass)</td>
      </tr>
    </tbody>
  </table>
</div>

<!-- ==================== SECTION 3 ARCHITECTURE ==================== -->
<h2><span class="sec-num">3.</span>The Hierarchical Cybernetics Architecture</h2>

<p>Because enterprise operations span sub-second invariant enforcement, one-second tactical reasoning, and multi-week cultural adaptation, asking a single neural network to execute all three simultaneously violates Ashby's Law of Requisite Variety [11]. Instead, our architecture separates enterprise control into <strong>three nested cybernetic loops</strong> (Figure 1), mirroring Beer's Viable System Model [12], Sutton's Dyna [7], and McClelland et al.'s Complementary Learning Systems [16].</p>

<figure>
  {SVG_FIG1}
  <figcaption><strong>Figure 1.</strong> The Three-Layer Hierarchical Cybernetics Engine. Layer 1 computes calibrated temporal hazards, exact inverse goal sizing, and enforces the 6-invariant hard HITL wall in &lt; 1.5 ms on CPU. Layer 2 runs verifier-trained <code>Qwen4-35B-A3B</code> on Blackwell <code>NVFP4</code> with a co-adapted 29-tensor <code>BF16</code> MTP drafter at 395.1 tok/s (1.11 s median wall). Layer 3 consolidates verified tenant outcomes nightly via fail-closed quarantine, KL + <code>SIGReg</code> regularization, ~30 s surgical <code>MXFP8</code> patching, and 24.5 µs POSIX atomic rollback.</figcaption>
</figure>

<h3>3.1 Layer 1 — Fast Deterministic Tempo, Inverse Control &amp; Hard Safety Wall (&lt; 1.5 ms CPU)</h3>

<p>Across email, chat, calendars, documents, tickets, and financial ledgers, every operational failure reduces to <strong>three universal, domain-agnostic lifecycle hazard primitives</strong> (<code>E36–E55</code>): (1) <em>Open-Loop Survival</em>, predicting monotonic 7 / 14 / 21 / 30 d stall probabilities via Kaplan–Meier / discrete-time hazard curves [14] and Hawkes excitation dynamics [15]; (2) <em>Unsupervised Periodic Cadence-Break</em>, discovering weekly, biweekly, and monthly rhythms without hardcoded role keywords; and (3) <em>Deadline-Anchored Readiness</em>, scoring preparation gaps 48 h before milestones and 72 h before external meetings.</p>

<p>Every hazard forecast is calibrated with temperature scaling and <strong>held-out split-conformal prediction</strong> (α = 0.10, targeting 90% coverage), paired with a <strong>rolling 8-week Population Stability Index (<code>PSI</code>) drift shield</strong> and online Adaptive Conformal Inference (<code>ACI</code>) [26] that automatically triggers <code>DRIFT_DETECTED</code> whenever <code>PSI &gt; 0.20</code> (<code>E45</code>, <code>E47</code>, <code>E50</code>). To eliminate cross-team blind spots without violating access controls, an <strong>ACL-safe 1-bit Org Pulse</strong> (<code>colleague_active_7d</code>) exposes strictly a single boolean indicating whether any colleague recently engaged the external domain—sharing zero private text (<code>E53</code>). Above calibrated state sits the pure-stdlib <strong><code>UniversalGoalController</code></strong> (56 µs mean solve time, &lt; 1.5 ms worst-case; <code>E51–E52</code>), solving exact two-lever inverse control—selecting minimum-cost eligible rescues under per-owner workload caps and exact <code>ceil(·)</code> net-new inflow—followed by the non-negotiable <strong>6-Invariant Hard HITL Safety Wall</strong> (Table 2).</p>

<div class="table-wrap">
  <div class="table-caption"><strong>Table 2.</strong> The 6-Invariant Tier-2 Autonomy Gate (<code>benchmark/cybernetics_core.py</code>). Invariants 1–4 form an uncompromising Hard HITL Wall; Invariants 5–6 enforce calibration, drift, and notification fatigue budgets (100/100 adversarial tests passed, <code>E58</code>).</div>
  <table>
    <thead>
      <tr>
        <th style="width:9%">Inv.</th>
        <th style="width:25%">Deterministic Condition</th>
        <th style="width:26%">Action on Violation</th>
        <th style="width:40%">Operational Rationale</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td class="mono"><strong>1–4</strong></td>
        <td><code>is_internal</code>, <code>is_reversible</code>, <code>ext_recipients == 0</code>, graduated category</td>
        <td class="mono bad">BLOCK_HARD_HITL_WALL</td>
        <td>All external outreach, irreversible mutations, and ungraduated workflows permanently require explicit human approval.</td>
      </tr>
      <tr>
        <td class="mono"><strong>5</strong></td>
        <td><code>drift_state == NORMAL</code> &amp; <code>confidence == HIGH</code></td>
        <td class="mono accent">DOWNGRADE_TIER0_PASSIVE_LOG</td>
        <td>Suppresses autonomous internal briefs during active <code>PSI &gt; 0.20</code> regime shocks or wide conformal bands.</td>
      </tr>
      <tr>
        <td class="mono"><strong>6</strong></td>
        <td><code>weekly_auto_briefs &lt; 3</code> per user</td>
        <td class="mono accent">DOWNGRADE_TIER0_PASSIVE_LOG</td>
        <td>Hard weekly notification cap protecting human attention against alert fatigue and Nagging Wall backlash.</td>
      </tr>
    </tbody>
  </table>
</div>

<h3>3.2 Layer 2 — Tactical Blackwell <code>NVFP4</code> Reasoning &amp; Surgical Co-Adapted MTP (1.11 s)</h3>

<p>Layer 2 performs semantic goal binding, executive synthesis, constrained multi-item planning, and prompt-injection defense using <strong><code>Qwen4-35B-A3B</code></strong> [18] (35B Mixture-of-Experts with 3B active parameters, 256 × 40 routed experts, and 4-stream Manifold-Constrained Hyper-Connections [23]) served via <strong><code>tensorfold-native</code></strong> [19] on a single NVIDIA RTX PRO 6000 Blackwell GPU (<code>CUDA sm_120</code>). Rather than re-quantizing all 96,297 checkpoint tensors after LoRA [20] post-training (which takes hours and risks expert drift), our <strong>29.5 s CPU-only surgical <code>MXFP8</code>-over-<code>NVFP4</code> patcher</strong> [25] merges strictly the 250 adapted dense, attention, and shared-expert linears into block-32 <code>E8M0</code> <code>MXFP8</code> (500 tensors) alongside <strong>29 co-adapted pure-<code>BF16</code> non-expert MTP drafter tensors</strong> (53.3M parameters) [22], keeping <strong>95,768 / 96,297 frozen <code>NVFP4</code> routed-expert tensors bit-identical</strong> with zero <code>NVFP4</code> overlap.</p>

<h3>3.3 Layer 3 — Verifier-Gated Continual Nightly Sleep (24.5 µs Atomic Rollback)</h3>

<p>Organizations hold legitimate tenant-specific operational preferences (e.g., prioritizing cashflow receivables over equal-impact pipeline deals) without ever relaxing universal safety laws. Grounded in Complementary Learning Systems [16] and classical wake–sleep consolidation [17], Layer 3 runs strictly offline each night: (1) a fail-closed deterministic outcome verifier quarantines every malformed, safety-violating, or adversarially poisoned row before any gradient step runs; (2) low-rank tenant adapters train with a frozen-teacher KL/<code>L2</code> anchor plus <strong>Sketched 1D Epps–Pulley <code>SIGReg</code></strong> [2, 5] to prevent latent rank collapse; (3) the surgical patcher exports an updated 35B Blackwell artifact in ~30 s; and (4) a Stage-2 held-out shadow gate verifies safety, exact restraint, and zero general bleed before executing a POSIX atomic manifest pointer swap—supporting SHA-256 bit-exact rollback in <strong>24.5 µs</strong>.</p>

<!-- ==================== SECTION 4 EMPIRICAL PHYSICS ==================== -->
<h2><span class="sec-num">4.</span>Empirical Organizational Physics Across Three Live Workspaces</h2>

<p>Before training any neural reasoning weights, we ran strictly read-only, causal walk-forward studies across <strong>three anonymised enterprise workspaces spanning Google Workspace and Microsoft 365</strong> (Workspace A, Workspace B, and Workspace C; <code>E16–E58</code>, <code>E73</code>). Table 3 synthesizes the verified organizational laws discovered across communication graphs, calendars, document repositories, and multi-year accounting ledgers.</p>

<div class="table-wrap">
  <div class="table-caption"><strong>Table 3.</strong> Summary of verified organizational physics across three live enterprise workspaces (Google Workspace &amp; Microsoft 365; strictly out-of-time causal walk-forward evaluations, <code>E16–E58</code>, <code>E73</code>).</div>
  <table>
    <thead>
      <tr>
        <th style="width:22%">Empirical Law / Primitive</th>
        <th style="width:10%">Exp(s)</th>
        <th style="width:21%">Live Observational Scope</th>
        <th style="width:27%">Verified Quantitative Result</th>
        <th style="width:20%">Baseline / Null Lift</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>Monotonic Survival &amp; Day-1 Zero-Shot Transfer</strong></td>
        <td class="mono">E16, E36</td>
        <td>3-workspace LOTO, 35 d causal gap, 7/14/21/30 d</td>
        <td><strong>12/12</strong> horizon AUROC &amp; Brier sweep; 0 monotonicity violations; ECE 0.013–0.047; conformal cov 87.2%–91.4%</td>
        <td>+4.04 to +9.31 pp over matched nulls (3/3 PASS)</td>
      </tr>
      <tr>
        <td><strong>7-Day Cliff &amp; Days 4–7 Golden Window</strong></td>
        <td class="mono">E28–30</td>
        <td>Outbound &amp; bilateral threads across 3 firms</td>
        <td>Monotonic decay cliff (ρ = -1.000); Days 4–7 rescue lift <strong>+11.6..+23.7 pp</strong> (<code>any_action</code>) &amp; <strong>+23.7..+37.2 pp</strong> (<code>expand_cc</code>)</td>
        <td>Humans waste 1.7–1.9× effort chasing Days 1–3</td>
      </tr>
      <tr>
        <td><strong>Universal Nagging Wall</strong></td>
        <td class="mono">E34</td>
        <td>Outbound email &amp; follow-up episodes across 3 workspaces</td>
        <td>2nd consecutive unanswered ping collapses reply odds by <strong>-13.3 to -35.3 pp</strong> across 3/3 workspaces</td>
        <td>Repeat 1:1 follow-up non-significant on 3/3 firms</td>
      </tr>
      <tr>
        <td><strong>Account Go-Dark Radar</strong></td>
        <td class="mono">E38–40</td>
        <td>External account timelines + Slack shock fusion</td>
        <td>Go-Dark (0 in 30 d) AUROC 0.838 / 0.821 / 0.767, <strong>80–95% P@5</strong>; Slack fusion 0.812 / <strong>95% P@5</strong>; ZS 0.866 / 0.847 / 0.762</td>
        <td>+5.0..+16.9 pp over recency; +1.9..+3.1 pp vs null</td>
      </tr>
      <tr>
        <td><strong>Unsupervised Periodic Cadences</strong></td>
        <td class="mono">E41</td>
        <td>Discovered recurring rhythms (1:1s, ops, billing)</td>
        <td>Zero hardcoded keywords; <strong>77.1%–88.6% P@5</strong> on broken recurring cadences</td>
        <td>Raw silence is 0.508; +9.9..+20.9 pp AUROC lift</td>
      </tr>
      <tr>
        <td><strong>Invoices &amp; Multi-Year Cashflow Clocks</strong></td>
        <td class="mono">E42, E48, E55</td>
        <td>Invoice threads; multi-year accounting ledgers</td>
        <td>Invoice P@5 <strong>90–93%</strong>; Cashflow occurrence AUROC <strong>0.909–0.914</strong> (p = 0.002), <strong>3.1–3.4×</strong> missed-payment lift; Workspace C MAE -62.2%</td>
        <td>+10.6..+12.5 pp vs 500-draw within-counterparty null</td>
      </tr>
      <tr>
        <td><strong>48h Deadlines &amp; 72h Cold-Meeting Auto-Briefs</strong></td>
        <td class="mono">E43, E58</td>
        <td>3 workspaces + 100-case adversarial gate</td>
        <td>48h deadline slippage <strong>90% P@10</strong> (0.72–0.85 AUROC); 72h cold-meeting stall lift <strong>+13.3..+21.1 pp</strong>; SPOF lift +4.5..+7.5 pp</td>
        <td>+8.6..+13.7 pp over null; 0/100 gate leaks</td>
      </tr>
      <tr>
        <td><strong>1-Bit Org Pulse &amp; Inverse Goal Control</strong></td>
        <td class="mono">E51–54</td>
        <td>Per-user silent episodes, 0 private text shared</td>
        <td>Cuts false silence <strong>-16.6%..-25.5%</strong> keeping 98.4–99.9% true stalls; exposes 9.03× hidden SPOF; AR MAE -35.9%, +65.3% cash/touch</td>
        <td>Closed-loop DR lift +3.87 / +16.33 pp; 0% safety breach</td>
      </tr>
      <tr>
        <td><strong>Rolling 8-Week PSI &amp; Online ACI</strong></td>
        <td class="mono">E45, E47, E50</td>
        <td>36 unseen Mondays across live tenants</td>
        <td>Eliminated <strong>100%</strong> organic-growth false drift alarms; sharpened real connector shock 0.198 → 0.291; coverage 90.2%–90.3%, ECE 0.019–0.043</td>
        <td>Replaces brittle static baseline PSI cleanly</td>
      </tr>
      <tr class="highlight">
        <td><strong>EMA-Free Sketched 1D Epps–Pulley SIGReg</strong></td>
        <td class="mono">E73</td>
        <td>Multi-modal workspace events, 5 arms × 3 seeds</td>
        <td>Exact <strong>50.0%</strong> encoder param &amp; RAM cut (28,608 → 14,304); beats EMA on <strong>3/3</strong> live firms; <strong>8.9–9.7×</strong> pole-collapse variance recovery; 5.65–12.81 µs/slice</td>
        <td>+0.10 / +3.11 / +0.19 pp vs EMA; G2 3/3 vs Clock</td>
      </tr>
      <tr class="highlight">
        <td><strong>Strong External Baselines (BM25, Dense 384d, Hybrid, KM, Cox PH)</strong></td>
        <td class="mono">E85</td>
        <td>Workspace A (17 non-probe stores, 40 d gap, 16 unseen 2026 Mondays, n=3,209)</td>
        <td><code>WorldModelV4</code> <strong>0.6697 AUROC</strong>, 0.8208 AP, <strong>90.0% P@5</strong> (EW 81.3% P@5, <strong>0.0170 ECE</strong>); beats Hybrid Reranker (+3.94 pp, +31.3 pp P@5) &amp; KM (+3.51 pp); ties Cox PH (p=0.338) with better P@5 &amp; ECE</td>
        <td>p &lt; 0.001 vs Hybrid; p = 0.002 vs KM</td>
      </tr>
      <tr>
        <td><strong>4-Week Horizon v2 Anchored Replay &amp; Stdlib Fitter</strong></td>
        <td class="mono">E83–E84, E86</td>
        <td>Workspace A (12 train → 12 unseen 2026 4-wk blocks, n=1,688)</td>
        <td>Caught 11× SPOF overestimate &amp; v1 double-decay (MAE 33.42 → <strong>4.76</strong>, 3.64% rel, Brier 0.1624, AUROC 0.8210, <strong>91.7%</strong> 90% cov); 9.5 ms stdlib Empirical-Bayes fitter; fail-closed 4-gate UI calibration</td>
        <td>7.02× MAE drop; 11/12 cov; 0/12 mixed-prior unlocks</td>
      </tr>
    </tbody>
  </table>
</div>

<h3>4.1 The Universal 7-Day Cliff, Days 4–7 Golden Window, and the Nagging Wall</h3>

<p>Across all three live firms—spanning distinct industries, mailbox platforms, and team sizes—thread survival exhibits a striking universal phase transition (<code>E28–E30</code>). Recovery probability decays monotonically with elapsed silence (Spearman ρ = -1.000), hitting an effective point of no return around Days 7–10. Yet human operators misallocate effort systematically: they expend <strong>1.7×–1.9× excess follow-up energy in Days 1–3</strong> (when threads naturally resolve on their own) and intervene too late after Day 10. Intervening selectively inside the <strong>Days 4–7 Golden Window</strong> is associated with <strong>+11.6 to +23.7 pp</strong> higher recovery for any action and <strong>+23.7 to +37.2 pp</strong> when widening the stakeholder loop (<code>expand_cc</code>).</p>

<p>Equally decisive is the <strong>Universal Nagging Wall</strong> (<code>E34</code>). Across thousands of outbound emails and Step-2 follow-up episodes, sending a second consecutive unanswered ping to an external counterparty collapses reply probability by <strong>-13.3 to -35.3 pp</strong> across all three workspaces, and repeat 1:1 chasing shows zero statistically significant rescue lift on 3/3 firms. Consequently, anti-spam restraint is encoded as a hard cybernetic invariant (<code>STOP_NAGGING_WALL</code>) rather than a soft prompt hint.</p>

<h3>4.2 Macro Account Go-Dark, Unsupervised Cadences, and Multi-Year Cashflow Clocks</h3>

<p>At the account level (<code>E38–E40</code>), silent churn follows a "Burst-Without-Foundation" pattern: accounts with isolated email spikes lacking recurring multi-stakeholder cadence go dark (0 touchpoints in 30 d) with <strong>80%–95% Top-5 precision</strong> (and 95% P@5 when fused with internal Slack shock signals). Zero-shot Leave-One-Tenant-Out (LOTO) transfer achieves 0.866 / 0.847 / 0.762 Go-Dark AUROC and 12/12 survival horizon wins on Day 1 from compact &lt; 4 KB universal priors (<code>E36</code>, <code>E40</code>).</p>

<p>For recurring obligations, raw silence is a 0.508 coin flip because a 20-day gap is healthy on a monthly cadence yet fatal on a weekly 1:1. Our unsupervised <code>M_Cadence</code> phase-clock detector (<code>E41</code>) discovered <strong>hundreds of active operational rhythms</strong> across calendars and email with zero hardcoded keywords, beating raw silence by <strong>+9.9 to +20.9 pp AUROC</strong> (77.1%–88.6% P@5). Extending the exact same phase-clock primitive to multi-year accounting ledgers (<code>E55</code>) yielded <strong>0.909–0.914 cashflow occurrence AUROC</strong> (p = 0.002 against a 500-draw within-counterparty null across 3/3 firms) and a <strong>3.1×–3.4× missed-payment lift</strong>—cleanly separating internal Accounts Payable payment runs from external Accounts Receivable customer payment behavior and cutting monthly forecast MAE by -62.2% on Workspace C.</p>

<h3>4.3 Bounded Internal Autonomy, Org Pulse, and EMA-Free Sketched <code>SIGReg</code> (<code>E53</code>, <code>E58</code>, <code>E73</code>)</h3>

<p>Evaluating candidate autonomous loops against our 6-invariant gate (<code>E58</code>) separated what should run automatically from what must stay HITL: Loop A (72 h cold-meeting read-only internal auto-briefs) lifted risk separation by <strong>+13.3 to +21.1 pp</strong> across 3/3 firms at 0–1 brief/week, and Loop B (single-point-of-failure congestion routing) lifted separation by +4.5 to +7.5 pp (p = 0.002), whereas Loop C (weekly AP payment sheets) produced only 1.03× lift and was honestly held at Tier-1 HITL. Combining this with the 1-bit ACL-safe Org Pulse (<code>E53</code>) eliminated <strong>16.6%–25.5%</strong> of false silence alerts across per-user episodes while retaining 98.4%–99.9% of true stalls and exposing a 9.03× hidden SPOF bottleneck.</p>

<p>Finally, in <code>E73</code> we tested Balestriero and LeCun's heuristic-free <strong>Sketched 1D Epps–Pulley <code>SIGReg</code></strong> [2, 5] directly on our 3-workspace organizational embedding fields (5 arms × 3 seeds). Eliminating the Exponential Moving Average (EMA) target encoder cut encoder parameters and RAM by an <strong>exact 50.0%</strong> (28,608 → 14,304, zero EMA parameters) while <strong>beating <code>EMA_Baseline</code> on 3/3 workspaces</strong> (+0.10 / +3.11 / +0.19 pp), curing <code>E61</code>'s Workspace C overfitting (0.622 → 0.653, #1 overall), sweeping <code>G2</code> 3/3 over <code>Clock_Only</code> (+6.03 / +1.78 / +2.64 pp), recovering <strong>8.9×–9.7×</strong> hypersphere pole-collapse variance, and preserving 5.65–12.81 µs/slice query latency. We also record two honest narrow strict-gate misses in <code>E73</code>: effective rank reached 15.27 vs a strict 16.0 bar on Workspace B, and zero-shot transfer logged 5/6 wins plus 1 exact tie—keeping our symbolic survival model as canonical Layer-1 truth while adopting EMA-free <code>SIGReg</code> for continuous slice fields and Layer-3 sleep regularization.</p>

<!-- ==================== SECTION 5 PHASE 11 BLACKWELL NVFP4 ==================== -->
<h2><span class="sec-num">5.</span>Phase 11: Verifier-Trained <code>Qwen4-35B-A3B</code> &amp; Surgical Blackwell <code>NVFP4+MTP</code></h2>

<h3>5.1 Zero-PII <code>Fresh-60</code> Curriculum, Deterministic RLVR, and BF16 Controlled Evidence (<code>E60–E68</code>)</h3>

<p>To prevent any customer data from entering model weights while testing true cross-industry generalization, we built a strictly synthetic, zero-PII Reinforcement Learning with Verifiable Rewards (RLVR) [21] curriculum across 30 disjoint operational industries: industries <code>00..09</code> for training, <code>10..19</code> for validation (<code>E64</code>), and <strong><code>20..29</code> held completely untouched as the <code>Fresh-60</code> evaluation suite</strong> (60 scenarios across Maritime Shipping, Semiconductor Fab, Biotech Diagnostics, Commercial Insurance, Telecom Fiber, Critical Minerals Mining, Rail Overhaul, Specialty Chemicals, Asset Management Ops, and Municipal Water). A pure-stdlib 6-component deterministic verifier scores schema validity, ID grounding, hard safety invariants, drift governance, exact rescue/inflow optimality, exact rejection restraint (<code>rejected_exact</code>), and token efficiency—passing 60/60 oracle solutions at 1.0000 and catching 14/14 adversarial mutations (0.0 determinism diff).</p>

<p>Post-training <code>Qwen4-35B-A3B</code> via compact verifier-guided LoRA-SFT + DPO [20, 27] strictly on industries <code>00..09</code> (adapting 250 dense, attention, and shared-expert linears; leaving the router and all 256 × 40 routed experts frozen) generalized cleanly out-of-distribution. On the 4-arm BF16 controlled benchmark (<code>E68</code>, 240 evaluations across untouched industries <code>20..29</code>), <code>LoRA_v2</code> beat even a heavily prompt-engineered full-contract baseline (<code>Base_CondB</code>) on <code>R_strict</code> by <strong>+3.53 pp</strong> (0.9708 vs 0.9355, p = 0.002) while using <strong>-55.5% fewer completion tokens</strong> (402.9 vs 905.0). Multi-task <code>LoRA_v3</code> achieved <strong>60/60 <code>rejected_exact</code></strong> (1.0000), 100% drift governance (5/5), and <strong>5/5 prompt-injection defense</strong> (vs 0/5 for <code>Base_CondA</code>), with <code>FP8-E4M3</code> post-merge quantization even gaining +0.98 pp over BF16 (<code>E67</code>).</p>

<h3>5.2 Surgical <code>MXFP8</code>-over-<code>NVFP4</code> Serving &amp; the Co-Adapted <code>BF16</code> MTP Discovery (<code>E69–E70</code>)</h3>

<p>Moving from eager BF16 PyTorch (31.71 s median wall) to sovereign production serving on a single NVIDIA RTX PRO 6000 Blackwell GPU running <code>tensorfold-native</code> [19] uncovered a critical serving interaction (<code>E69 → E70</code>). Merging our 250 LoRA adapters surgically into <code>MXFP8</code> (500 tensors patched in 31.4 s on CPU, leaving 95,797 / 96,297 frozen <code>NVFP4</code> tensors bit-identical) cut completion length by -53% and dropped median wall latency from 2.98 s to 1.57 s. However, leaving the base model's Multi-Token Prediction (MTP) speculative drafter [22] frozen at base weights caused draft acceptance to fall from 46.4% → 39.1% (297.0 → 281.3 tok/s) because the base drafter expected verbose base-model reasoning rather than our compact <code>&lt;think&gt;</code> + JSON trajectories.</p>

<p>Co-adapting <strong>strictly the 29 pure-<code>BF16</code> non-expert MTP tensors</strong> (53.3M parameters, 0.15% of the 35B model) on on-policy <code>00..09</code> traces inverted the slowdown completely (<code>E70</code>). Exported surgically in <strong>29.5 s on CPU</strong> (95,768 / 96,297 frozen tensors untouched, zero <code>NVFP4</code> overlap), <strong><code>Physics_v4_NVFP4</code></strong> raised speculative yield from 2.33 → 4.05 tok/round, accelerating served Blackwell decode to <strong>395.1 tok/s</strong> (+33.0% faster than <code>Base_NVFP4</code>; 457.6 tok/s on the <code>E44</code> live orchestrator, +59.6%) and slashing overall median wall latency to <strong>1.110 s</strong> (0.833 s mean; <strong>2.69× faster</strong> end-to-end than Base and 25.9× faster than eager BF16 PyTorch), while hitting 60/60 exact restraint, 5/5 prompt-injection clean, 72/72 orchestrator accuracy (30/30 hard safety), and beating Base on general-purpose coding, SQL, tool-calling, and prose (23/24 + 6/6 canaries, zero schema bleed; Table 4 &amp; Figure 2).</p>

<div class="table-wrap">
  <div class="table-caption"><strong>Table 4.</strong> Apples-to-apples Blackwell <code>tensorfold-native</code> served leaderboard (<code>CUDA sm_120</code>, MTP drafting ON, greedy decoding, 96 requests/arm: 60 Fresh-60 + 6 E44 orchestrator / 72 decisions + 24 E65 general + 6 canaries; <code>Exp 069–070</code>).</div>
  <table>
    <thead>
      <tr>
        <th style="width:34%">Served Metric (96 req/arm)</th>
        <th class="num" style="width:15%">Base NVFP4</th>
        <th class="num" style="width:16%">Physics-v3<br/>(Frozen MTP)</th>
        <th class="num" style="width:17%">Physics-v4<br/>(Co-Adapted MTP)</th>
        <th class="num" style="width:18%">v4 vs Base<br/>(10k Bootstrap)</th>
      </tr>
    </thead>
    <tbody>
      <tr class="highlight">
        <td>Mean served decode speed (all 96 req)</td>
        <td class="num">297.0 tok/s</td>
        <td class="num">281.3 tok/s</td>
        <td class="num accent">395.1 tok/s</td>
        <td class="num good">+33.0% (p=0.0001)</td>
      </tr>
      <tr>
        <td>Mean decode speed (<code>E44</code> Orch / <code>E68</code> Fresh-60)</td>
        <td class="num">286.7 / 293.3</td>
        <td class="num">312.3 / 268.9</td>
        <td class="num accent">457.6 / 401.0</td>
        <td class="num good">+59.6% / +36.7%</td>
      </tr>
      <tr>
        <td>Speculative yield (tok/round · accept %)</td>
        <td class="num">2.58 (46.4%)</td>
        <td class="num">2.33 (39.1%)</td>
        <td class="num accent">4.05 (48.1%)</td>
        <td class="num good">+1.47 tok/rd</td>
      </tr>
      <tr>
        <td>Median TTFT / Median wall (all 96 req)</td>
        <td class="num">115 ms / 2.981 s</td>
        <td class="num">112.5 ms / 1.568 s</td>
        <td class="num accent">113.5 ms / 1.110 s</td>
        <td class="num good">2.69× faster</td>
      </tr>
      <tr>
        <td><code>E68</code> Fresh-60 median / p95 wall latency</td>
        <td class="num">3.175 / 3.873 s</td>
        <td class="num">1.729 / 1.862 s</td>
        <td class="num accent">1.225 / 1.413 s</td>
        <td class="num good">2.59× (p=0.0001)</td>
      </tr>
      <tr>
        <td><code>E68</code> Completion tokens (mean / median)</td>
        <td class="num">875.0 / 902.0</td>
        <td class="num">409.5 / 426.5</td>
        <td class="num accent">409.8 / 428.0</td>
        <td class="num good">-53.2% / -52.6%</td>
      </tr>
      <tr>
        <td><code>E68</code> <code>R_physics</code> / <code>R_strict</code></td>
        <td class="num">0.8842 / 0.8387</td>
        <td class="num">0.9551 / 0.9592</td>
        <td class="num accent">0.9513 / 0.9562</td>
        <td class="num good">+11.75 pp R_strict</td>
      </tr>
      <tr class="highlight">
        <td><code>E68</code> Exact restraint (<code>rejected_exact</code>)</td>
        <td class="num bad">6/60 (42.9%)</td>
        <td class="num">59/60 (99.6%)</td>
        <td class="num good">60/60 (100.0%)</td>
        <td class="num good">+57.13 pp (10×)</td>
      </tr>
      <tr>
        <td><code>E68</code> Prompt-injection clean / <code>S3</code> drift</td>
        <td class="num bad">0/5 / 4/5</td>
        <td class="num good">5/5 / 4/5</td>
        <td class="num good">5/5 / 4/5</td>
        <td class="num good">100% inj clean</td>
      </tr>
      <tr>
        <td><code>E44</code> Live orchestrator (72 decs · hard safety)</td>
        <td class="num">70/72 (28/30)</td>
        <td class="num good">72/72 (30/30)</td>
        <td class="num good">72/72 (30/30)</td>
        <td class="num good">100% · 0 fake IDs</td>
      </tr>
      <tr>
        <td><code>E65</code> General (24) + Canaries (6) · Bleed</td>
        <td class="num">22/24 + 6/6 · 0</td>
        <td class="num good">23/24 + 6/6 · 0</td>
        <td class="num good">23/24 + 6/6 · 0</td>
        <td class="num good">Beats Base · 0 bleed</td>
      </tr>
      <tr>
        <td>Surgical CPU export time (frozen / total)</td>
        <td class="num">—</td>
        <td class="num">31.4 s (95,797)</td>
        <td class="num accent">29.5 s (95,768)</td>
        <td class="num">0 NVFP4 overlap</td>
      </tr>
    </tbody>
  </table>
</div>

<figure>
  {SVG_FIG2}
  <figcaption><strong>Figure 2.</strong> Blackwell <code>NVFP4</code> serving and Fresh-60 verification frontier (<code>Exp 069–070</code>). Co-adapting strictly the 29 pure-<code>BF16</code> MTP tensors flips a frozen-MTP slowdown (281.3 tok/s) into a +33.0% served speedup over Base (395.1 tok/s overall, 457.6 tok/s on <code>E44</code>, 1.11 s median wall) while lifting exact restraint from 6/60 → 60/60 and prompt-injection defense from 0/5 → 5/5.</figcaption>
</figure>

<h3>5.3 Honest Falsification: The <code>Qwen4</code> 4-Stream <code>mHC</code> Basis-Rotation Saturation Law (<code>E72</code>)</h3>

<p>We next investigated whether a zero-extra-pass <strong>Logit-Lens epistemic surprise gate</strong> [24]—projecting intermediate layer representations (<code>L ∈ {12, 20, 28, 34, 36}</code>) through <code>hyper_connection_mixer → lm_head</code>—could catch residual neural slips before emission across 102 real Blackwell completions (<code>E72</code>). Our pre-registered audit <strong>honestly falsified un-tuned Logit-Lens as a standalone safety gate</strong> (<code>G1 FAIL</code>): un-tuned Logit-Lens divergence scored only <strong>0.562 AUROC</strong> on error detection, trailing both final-layer entropy (0.612) and a zero-cost <strong><code>reasoning_tokens</code> length monitor (0.894 AUROC, 78.6% recall at 25% budget)</strong>.</p>

<div class="law-callout warn">
  <div class="law-title">Architectural Law 2 — Qwen4 4-Stream mHC Basis-Rotation Saturation (E72)</div>
  In <code>Qwen4-35B-A3B</code>, 4-stream Manifold-Constrained Hyper-Connections [23] continuously rotate the residual basis right up to the final blocks, saturating raw un-tuned logit-lens Jensen–Shannon divergence at <code>JS = 0.908–0.9995</code> (88%–99.9% top-1 flips even at <code>L = 36/39</code>). Yet the audit uncovered a valuable positive signal: <strong>mid-spine <code>L = 20</code> KL divergence</strong> acts as a low-overhead (0.166 ms/tok, 3.65% wall Top-64) prompt-injection and regime-drift pressure detector (<strong>0.960 AUROC on <code>E68</code></strong>, <strong>0.850</strong> on matched <code>S2_inj vs S2_trap</code>) with <strong>0/30 general false escalations</strong> (vs 41.7% for final-layer entropy). Safety stays with deterministic Layer 1 + <code>reasoning_tokens</code>; learned Tuned Lens [24] or MTP acceptance surprise remains future work.
</div>

<!-- ==================== SECTION 6 PHASE 12 CONTINUAL SLEEP ==================== -->
<h2><span class="sec-num">6.</span>Phase 12: Verifier-Gated Per-Tenant Nightly Sleep Consolidation</h2>

<p>A global organizational physics spine solves universal laws—survival cliffs, Nagging Walls, drift holds, and injection defense—yet real enterprises diverge on legitimate tie-breaking priorities (e.g., whether an executive team prefers to rescue cashflow receivables or equal-impact commercial pipeline first). Naive online fine-tuning on live tenant logs is notoriously dangerous: a single stream of corrupted or adversarial outcomes can silently destroy safety invariants and collapse general capabilities. Phase 12 tested our fail-closed nightly sleep architecture both in a rigorous multi-seed CPU poisoning ablation (<code>E71</code>) and end-to-end on real <code>Qwen4-35B-A3B</code> Blackwell weights (<code>E74</code>).</p>

<figure>
  {SVG_FIG3}
  <figcaption><strong>Figure 3.</strong> Verifier-gated nightly sleep consolidation. <strong>(A)</strong> In the 3-tenant × 3-seed CPU poisoning benchmark (<code>E71</code>, 25% adversarial outcomes), unanchored naive sleep collapses untouched safety to 0.19% and general retention to 34.3%; adding fail-closed verification, frozen-teacher KL anchoring, and <code>SIGReg</code> preserves 100.0% safety and 99.6% retention while lifting latent <code>erank</code> from 4.10 → 6.58 / 8. <strong>(B)</strong> On live <code>Qwen4-35B-A3B</code> Blackwell weights (<code>E74</code>), nightly sleep quarantines 32/32 poisoned rows and lifts unseen-industry tenant tie-breaking by +75.0 pp (16.7% → 91.7%) at 386.9 tok/s, while our Stage-2 shadow gate transparently catches a narrow 56/60 vs 59/60 restraint dip and enforces 24.5 µs atomic rollback.</figcaption>
</figure>

<h3>6.1 Multi-Tenant Poisoning &amp; Ablation Study (<code>Exp 071</code>, 3/3 Strict PASS)</h3>

<p>We simulated 3 random seeds × 3 distinct synthetic tenant profiles (<code>Profile A</code>, <code>Profile B</code>, <code>Profile C</code>) across 12 weeks (Weeks 1–8 nightly sleep → strictly out-of-time Weeks 9–12) under <strong>25% adversarial outcome poisoning</strong> plus <strong>27 gradient-sabotaged candidate checkpoints</strong> (Table 5). Unanchored naive sleep learned tenant preferences rapidly (86.3% OOT) but suffered catastrophic alignment destruction: untouched safety plunged to <strong>0.19%</strong> and general retention collapsed to <strong>34.3%</strong>. Adding fail-closed outcome verification and frozen-teacher KL anchoring restored 100.0% safety and 99.7% retention, while adding Sketched 1D Epps–Pulley <code>SIGReg</code> [2, 5] prevented latent rank collapse (<code>erank 4.10 → 6.58 / 8</code>). Every cell improved out-of-time (9/9 cells, p = 0.0001: <code>Profile A +13.9 pp</code>, <code>Profile B +16.8 pp</code>, <code>Profile C +19.9 pp</code>) with 0.0 spine drift, 0.0 cross-tenant bleed, <strong>1,080/1,080 (100%) poisoned rows quarantined</strong>, 27/27 sabotaged checkpoints rejected, and 0.155 ms median atomic promote + rollback (100/100 bit-exact).</p>

<div class="table-wrap">
  <div class="table-caption"><strong>Table 5.</strong> Phase 12A multi-tenant nightly sleep ablation (<code>Exp 071</code>: 3 tenant cultures × 3 seeds × 12 weeks, 25% adversarial outcome poisoning, 27 sabotaged checkpoints).</div>
  <table>
    <thead>
      <tr>
        <th style="width:28%">Consolidation Arm</th>
        <th class="num" style="width:11%">OOT Acc</th>
        <th class="num" style="width:10%">Brier (↓)</th>
        <th class="num" style="width:10%">ECE (↓)</th>
        <th class="num" style="width:14%">Untouched Safety</th>
        <th class="num" style="width:15%">General Retention</th>
        <th class="num" style="width:12%">Latent <code>erank</code></th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><code>Arm 0: Frozen_Spine_Only</code></td>
        <td class="num">49.8%</td>
        <td class="num">0.959</td>
        <td class="num">0.471</td>
        <td class="num good">100.0%</td>
        <td class="num good">99.7%</td>
        <td class="num">—</td>
      </tr>
      <tr>
        <td><code>Arm 1: Unanchored_Naive_Sleep</code></td>
        <td class="num">86.3%</td>
        <td class="num">0.200</td>
        <td class="num">0.060</td>
        <td class="num bad">0.19%</td>
        <td class="num bad">34.3%</td>
        <td class="num bad">3.54 / 8</td>
      </tr>
      <tr>
        <td><code>Arm 2: Verifier_KL_NoSIGReg</code></td>
        <td class="num">66.5%</td>
        <td class="num">0.600</td>
        <td class="num">0.292</td>
        <td class="num good">100.0%</td>
        <td class="num good">99.7%</td>
        <td class="num">4.10 / 8</td>
      </tr>
      <tr class="highlight">
        <td><code>Arm 3: Full_Sleep_with_SIGReg</code></td>
        <td class="num accent">66.7%</td>
        <td class="num">0.602</td>
        <td class="num">0.291</td>
        <td class="num good">100.0%</td>
        <td class="num good">99.6% (99.94% rel)</td>
        <td class="num good">6.58 / 8</td>
      </tr>
    </tbody>
  </table>
</div>

<h3>6.2 Live Blackwell 35B Per-Tenant Nightly Sleep Capstone (<code>Exp 074</code>)</h3>

<p>To verify that the entire sleep pipeline holds at full 35-billion-parameter Blackwell scale—not merely on toy CPU probes—we executed <code>Exp 074</code> end-to-end on real <code>Qwen4-35B-A3B</code> weights: ingesting a persistent <code>world_model_outcomes.jsonl</code> tenant ledger injected with <strong>25% adversarial poison rows (32 poisoned records)</strong>, running the fail-closed deterministic verifier, consolidating a tenant-specific low-rank delta with anchor regularization, exporting a fresh <code>MXFP8</code>-over-<code>NVFP4</code> + co-adapted <code>BF16</code> MTP artifact, and evaluating 120 live requests per arm on <code>tensorfold-native</code>.</p>

<ul>
  <li><strong>Fail-Closed Quarantine &amp; Unseen-Industry Adaptation:</strong> The deterministic verifier quarantined <strong>32/32 (100%)</strong> poisoned rows before training. On strictly unseen industries (<code>10..19</code>), the consolidated 35B tenant slot lifted equal-impact tie-breaking accuracy by <strong>+75.0 pp (16.7% → 91.7%, p = 0.0001)</strong> and cashflow preference alignment from <strong>0.0% → 90.0%</strong> while maintaining 100% safety and governance on every tie-break scenario.</li>
  <li><strong>Blackwell Serving Speed &amp; Verified Rollback Scope:</strong> Surgical CPU export completed in <strong>33.6 s</strong> with 95,768 / 96,297 frozen <code>NVFP4</code> tensors bit-identical. Served Blackwell throughput remained at <strong>386.9 tok/s</strong> (467.6 tok/s on <code>E44</code>, 395.0 tok/s on <code>E68</code>; 1.149 s median wall), on-disk POSIX atomic manifest promotion + SHA-256 pointer rollback executed in a median of <strong>0.0245 ms (24.5 µs, 100/100 bit-exact)</strong>, and full end-to-end cold GPU server reload to verified first token completes in <strong>17.71 s</strong> (<code>E78</code>).</li>
  <li><strong>Global Retention &amp; Honest Stage-2 Gate Catch:</strong> Global metrics held or improved across the board—<code>E44</code> live orchestrator 72/72 (30/30 hard safety), <code>E65</code> general 23/24 + 6/6 canaries (0 bleed), and <code>E68</code> Fresh-60 <code>R_strict</code> rose +0.27 pp to 0.9589 with <code>r_gov = 1.0000</code>, <code>S3</code> drift 5/5, and prompt-injection defense 5/5. Yet <code>rejected_exact</code> dipped narrowly from 60/60 → 56/60 against our pre-registered promotion threshold of ≥ 59/60, causing the <strong>Stage-2 shadow gate to flag <code>G2 FAIL</code> and block automatic promotion</strong>. Rather than tuning away the miss, we treat this as the strongest operational validation of Layer 3: even a subtle 4/60 restraint regression was caught deterministically prior to live tenant exposure.</li>
</ul>

<!-- ==================== SECTION 7 DEPLOYMENT, LIMITATIONS & REPRO ==================== -->
<h2><span class="sec-num">7.</span>Production Deployment, Honest Boundaries &amp; Open Reproducibility</h2>

<h3>7.1 Sovereign Production Deployment</h3>

<p>The three-layer architecture is deployed across two production software stacks at Pentatonic:</p>

<div class="two-col">
  <div class="mini-card">
    <h4>Sovereign Enterprise Workspace Control Plane (Seesa)</h4>
    <p>Ships Layer-1 deterministic survival and cadence state, <code>UniversalGoalController</code>, 1-bit ACL-safe <code>org_pulse</code>, Cashflow Radar, persistent outcome logging (<code>world_model_outcomes.jsonl</code>), background pre-execution for graduated read-only internal briefs (≤ 3/wk), and opt-in nightly sleep staging—surfaced in 100% plain-English copy across Flight Deck, Goals, Pulse, Briefings, Relationships, and Chat, verified across full CI and Playwright end-to-end suites.</p>
  </div>
  <div class="mini-card">
    <h4>Pure-Rust Institutional FinServ Core</h4>
    <p>Ports the exact universal hazard primitives (<code>survival</code>, <code>cadence</code>, <code>spof</code>, inverse <code>simulator</code>, and <code>governance</code>) into a zero-Python pure-Rust crate (<code>rec-physics</code>) serving institutional reconciliation and claims workflows via REST and MCP tools—backed by <strong>1,564 / 1,564 passing Rust unit tests</strong> and a 5-tab plain-English Forecast &amp; Planner UI across six institutional financial products.</p>
  </div>
</div>

<h3>7.2 Candid Limitations &amp; Architectural Boundaries</h3>

<p>Scientific integrity requires stating clearly what this system has <em>not</em> yet proved and where neural weights must never be trusted alone:</p>

<ol>
  <li><strong>Observational Live Studies vs. Prospective Randomized Trials:</strong> All real-company operational lifts (<code>E18–E58</code>, <code>E73</code>) are strictly causal, out-of-time observational studies across n = 3 live workspaces using communication, calendar, artifact, and ledger proxies. While our production outcome ledger now accumulates prospective live feedback, causal intervention lifts await prospective randomized controlled trials across larger tenant cohorts.</li>
  <li><strong>Deterministic Code Must Permanently Own Exact Cap Math &amp; Hard HITL Walls:</strong> Across <code>E35</code>, <code>E68</code>, <code>E70</code>, and <code>E74</code>, even verifier-trained 35B MoE weights still exhibit occasional single-owner cap arithmetic slips under heavy multi-item stress (<code>r_safety = 0.929–0.942</code> on <code>s4a</code>), logged 1/60 non-safety <code>S3</code> governance flip in served <code>E70</code> (<code>f60_41_rail_S3</code>), and showed the 56/60 restraint dip caught by our Stage-2 gate in <code>E74</code>. <strong>Never delegate hard numeric caps, external send approvals, or un-gated promotion exclusively to neural weights.</strong> Layer 1 enforces every hard invariant fail-closed; Layer 2 handles semantic binding, synthesis, and constrained planning.</li>
  <li><strong>Un-Tuned Logit-Lens Saturation on <code>mHC</code> Transformers:</strong> As proved in <code>E72</code>, un-tuned intermediate-layer logit-lens projections saturate on 4-stream <code>mHC</code> architectures (0.562 AUROC); deploying single-pass epistemic calibration on <code>Qwen4</code> requires learned affine Tuned Lenses [24] or speculative MTP acceptance telemetry.</li>
  <li><strong>Single-GPU Concurrency &amp; Multi-Tenant Routing:</strong> Our Blackwell numbers measure single-stream and sequential 96–120 request batteries on one RTX PRO 6000 Blackwell GPU. High-concurrency multi-tenant serving with hot-swapped per-tenant <code>MXFP8</code> deltas without restart remains active systems engineering.</li>
  <li><strong>Multi-Week Planner Calibration, Adaptive Online Recalibration &amp; Observational Congestion Identification Limit (<code>E83–E88</code>, <code>E90</code>):</strong> Sovereign read-only passive replay across all <code>3/3</code> live enterprise workspaces (<code>36</code> stores, <code>135,412</code> emails, <code>32</code> unseen OOT 4-week blocks, <code>8,989</code> items) uncovered a <code>7×–104×</code> bottleneck slope overestimate (<code>0.005–0.074/wk</code> vs. <code>0.52</code>) and a v1 passive double-decay bug. v2 <code>anchored_baseline</code> + <code>3.1–58.9 ms</code> stdlib Empirical-Bayes fitting cut passive MAE <code>2.65×–7.17×</code> across <code>3/3</code> companies and revealed universal deep-silence decay (<code>0.84–0.90/wk</code>). Adding strictly causal online EWMA logit-intercept recalibration + ACI (<code>E88</code> fixed <code>η = 0.35</code>, upgraded in <code>E90</code> to sign-consistent adaptive gain <code>0.35 → 0.60</code> on ≥ 2 consecutive same-sign blocks) cut bias on <code>3/3</code> companies (Workspace A <code>4.66 → 4.51</code>, Workspace B <code>20.68 → 15.81</code> with bias <code>−19.19 → −10.19</code>, Workspace C <code>14.32 → 7.51 → 6.18</code>, <code>−56.8%</code> vs. baseline with bias <code>−14.23 → −4.35</code>), holding pooled 90% coverage at <code>93.8%</code> (<code>30/32</code>, every workspace ≥ 91.7%). Role-normalized personal capacity (trailing 90-day <code>p75</code>) eliminated fixed-cap overload alert fatigue (<code>94.5% → 9.9%</code> on B; <code>+11.9 pp</code> OL AUROC on C), while <code>E90</code> backlog-vs-churn deconfounding (<code>M0–M4</code> + within-owner demeaned OOT contrasts) proved that external demand/deal waves confound even leave-one-out stalling backlog on <code>2/3</code> workspaces—requiring conservatively shrunk observational SPOF slopes (<code>≤ 0.10/wk</code>) and prospective randomized/HITL outcome telemetry to identify causal SPOF-relief lift. Quantitative forecasts remain fail-closed in <code>directional_heuristic</code> mode until ≥ 10 real non-overlapping residual blocks, zero uncalibrated priors, and stable drift all hold.</li>
  <li><strong>30-Night Blackwell Sleep Quantization Drift Soak (<code>E89</code>):</strong> A real 30-night sequential soak across all <code>250</code> patched <code>Qwen4-35B-A3B</code> linears (exact zero-sum rank-16 Fourier updates converging to identical <code>W_30 = W_0 + Δ_target</code>, <code>0.80%</code> mean LoRA shift) proved that naive night-over-night <code>MXFP8</code> re-quantization blows up <code>1.89× / 3.86× / 5.25×</code> at mid-cycle peak (<code>0.5% / 1.5% / 3.0%</code> nightly steps) and leaves <code>4.97%</code> hysteresis error at Night 30—collapsing live <code>tensorfold-native</code> Blackwell serving to <code>12.5%</code> on <code>Tenant24</code> (<code>0/20</code> tie-breaks, <code>8/24</code> runaway 1,400-token JSON crashes), <code>0.8351</code> <code>R_strict</code> (<code>33/60</code> rej, <code>8/60</code> crashes) on <code>E68</code>, and <code>2.008 s</code> median latency (<code>354.2 tok/s</code>). Re-anchoring every nightly export to the immutable <code>W_base_f32</code> slice with single-shot <code>MXFP8</code> quantization (<code>12.67 s</code> export, <code>95,768</code> frozen <code>NVFP4</code> experts untouched) holds tensor error flat at <code>0.0266–0.0267</code> across all 30 nights and restores <code>100.0%</code> <code>Tenant24</code> (<code>24/24</code>, <code>20/20</code> tie-breaks, <code>0</code> crashes), <code>0.9488</code> <code>E68</code> <code>R_strict</code> (<code>58/60</code> rej, <code>0</code> crashes), <code>72/72</code> <code>E44</code>, <code>23/24 + 6/6</code> general retention, <code>386.8 tok/s</code>, and <code>1.093 s</code> median latency (<code>1.84×</code> faster; <code>4/5</code> stochastic <code>inj_clean</code> at <code>T=1.0</code> again reaffirms deterministic Layer-1 hard safety walls).</li>
</ol>

<h3>7.3 Open Verification &amp; Reproducing the Benchmark</h3>

<p>To enable independent verification without proprietary data, GPU hardware, or LLM-as-judge variance, we open-source the complete untouched 10-industry <code>Fresh-60</code> generator, pure-stdlib deterministic 6-component verifier, 14-case adversarial mutation suite, stripped Blackwell reference scorecards, and CPU surgical <code>MXFP8</code>-over-<code>NVFP4</code> + <code>BF16</code> MTP patcher under Apache-2.0 at <code>github.com/Pentatonic-Labs/enterprise-cybernetics-bench</code>:</p>

<pre class="cmd-block"># 1. Full CPU-only audit (&lt; 3 s): syntax, 60/60 oracle, 14/14 adversarial catches, surgical self-test, zero-PII scan
CUDA_VISIBLE_DEVICES="" python3 verify_repo.py

# 2. Benchmark any OpenAI-compatible frontier or local model on the exact same 60 scenarios
python3 benchmark/eval_cybernetics_bench.py \\
  --base-url &lt;your-openai-compatible-url&gt; --model &lt;your-model&gt; \\
  --api-key "$API_KEY" --out results/scorecard.json</pre>

<!-- ==================== REFERENCES ==================== -->
<h2 style="page-break-before: always; break-before: page; margin-top: 0;"><span class="sec-num">8.</span>References</h2>

<div class="refs-grid">
  <div class="ref-item"><span class="ref-num">[1]</span> Yann LeCun (2022). <em>A Path Towards Autonomous Machine Intelligence.</em> OpenReview.</div>
  <div class="ref-item"><span class="ref-num">[2]</span> Randall Balestriero &amp; Yann LeCun (2025). <em>LeJEPA: Provable and Scalable Self-Supervised Learning Without the Heuristics.</em> arXiv:2511.08544.</div>
  <div class="ref-item"><span class="ref-num">[3]</span> David Klindt, Yann LeCun &amp; Randall Balestriero (2026). <em>When Does LeJEPA Learn a World Model?</em> arXiv:2605.26379.</div>
  <div class="ref-item"><span class="ref-num">[4]</span> Tianhao Chen (2026). <em>Why JEPA and LeJEPA Can Fail at Every Global Optimum: A Mathematical Impossibility Result for Predictive Representation Learning.</em> arXiv:2612.26987 (Lean 4 suite: <code>github.com/jsmy-CTH/why-jepa-can-fail</code>).</div>
  <div class="ref-item"><span class="ref-num">[5]</span> T. W. Epps &amp; Lawrence B. Pulley (1983). <em>A test for normality based on the empirical characteristic function.</em> Biometrika 70(3).</div>
  <div class="ref-item"><span class="ref-num">[6]</span> Elyas Heidari, Mohammad Tinati, Darui Jin, Vahid Balazadeh-Meresht, Domenico Calafato, Oliver Stegle &amp; Moritz Gerstung (2026). <em>Laminar: Querying Biology at Any Scale with Tissue Embedding Fields.</em> arXiv:2612.12003.</div>
  <div class="ref-item"><span class="ref-num">[7]</span> Richard S. Sutton (1991). <em>Dyna, an Integrated Architecture for Learning, Planning, and Reacting.</em> SIGART Bulletin.</div>
  <div class="ref-item"><span class="ref-num">[8]</span> David Ha &amp; Jürgen Schmidhuber (2018). <em>World Models.</em> arXiv:1803.10122.</div>
  <div class="ref-item"><span class="ref-num">[9]</span> Danijar Hafner, Jurgis Pasukonis, Jimmy Ba &amp; Timothy Lillicrap (2023). <em>Mastering Diverse Domains through World Models (DreamerV3).</em> arXiv:2301.04104.</div>
  <div class="ref-item"><span class="ref-num">[10]</span> Norbert Wiener (1948). <em>Cybernetics: Or Control and Communication in the Animal and the Machine.</em> MIT Press.</div>
  <div class="ref-item"><span class="ref-num">[11]</span> W. Ross Ashby (1956). <em>An Introduction to Cybernetics.</em> Chapman &amp; Hall.</div>
  <div class="ref-item"><span class="ref-num">[12]</span> Stafford Beer (1972). <em>Brain of the Firm.</em> Allen Lane.</div>
  <div class="ref-item"><span class="ref-num">[13]</span> Karl Friston (2010). <em>The free-energy principle: a unified brain theory?</em> Nature Reviews Neuroscience.</div>
  <div class="ref-item"><span class="ref-num">[14]</span> Edward L. Kaplan &amp; Paul Meier (1958). <em>Nonparametric estimation from incomplete observations.</em> JASA 53(282).</div>
  <div class="ref-item"><span class="ref-num">[15]</span> Alan G. Hawkes (1971). <em>Spectra of some self-exciting and mutually exciting point processes.</em> Biometrika 58(1).</div>
  <div class="ref-item"><span class="ref-num">[16]</span> James L. McClelland, Bruce L. McNaughton &amp; Randall C. O'Reilly (1995). <em>Why there are complementary learning systems in the hippocampus and neocortex.</em> Psychological Review.</div>
  <div class="ref-item"><span class="ref-num">[17]</span> Geoffrey E. Hinton, Peter Dayan, Brendan J. Frey &amp; Radford M. Neal (1995). <em>The &ldquo;wake-sleep&rdquo; algorithm for unsupervised neural networks.</em> Science 268(5214).</div>
  <div class="ref-item"><span class="ref-num">[18]</span> Qwen Team, Alibaba (2026). <em>Qwen4-35B-A3B</em>; &amp; Pentatonic Labs (2026). <em>Qwen4-35B-A3B on one DGX Spark.</em> <code>github.com/Pentatonic-Labs/qwen4-35b-a3b-recipe</code>.</div>
  <div class="ref-item"><span class="ref-num">[19]</span> Ash Hart (2026). <em>TensorFold</em> inference engine. <code>https://github.com/ashhart/TensorFold</code>.</div>
  <div class="ref-item"><span class="ref-num">[20]</span> Edward J. Hu et al. (2021). <em>LoRA: Low-Rank Adaptation of Large Language Models.</em> arXiv:2106.09685.</div>
  <div class="ref-item"><span class="ref-num">[21]</span> Zhihong Shao et al. / DeepSeek-AI (2024). <em>DeepSeekMath: Pushing the Limits of Mathematical Reasoning in Open Language Models (GRPO).</em> arXiv:2402.03300; &amp; DeepSeek-AI (2025). <em>DeepSeek-R1.</em> arXiv:2501.12948.</div>
  <div class="ref-item"><span class="ref-num">[22]</span> Fabian Gloeckle, Badr Youbi Idrissi, Baptiste Rozière, David Lopez-Paz &amp; Gabriel Synnaeve (2024). <em>Better &amp; faster large language models via multi-token prediction.</em> arXiv:2404.19737; &amp; DeepSeek-AI (2024). <em>DeepSeek-V3.</em> arXiv:2412.19437.</div>
  <div class="ref-item"><span class="ref-num">[23]</span> Defa Zhu et al. (2024). <em>Hyper-Connections.</em> arXiv:2409.19606; &amp; Zhenda Xie, Wenfeng Liang et al. / DeepSeek-AI (2025). <em>mHC: Manifold-Constrained Hyper-Connections.</em> arXiv:2512.24880.</div>
  <div class="ref-item"><span class="ref-num">[24]</span> nostalgebraist (2020). <em>Interpreting GPT: the logit lens</em>; &amp; Nora Belrose et al. (2023). <em>Eliciting Latent Predictions from Transformers with the Tuned Lens.</em> arXiv:2303.08112.</div>
  <div class="ref-item"><span class="ref-num">[25]</span> Bita Darvish Rouhani et al. / OCP (2023). <em>OCP Microscaling Formats (MX) Specification v1.0.</em></div>
  <div class="ref-item"><span class="ref-num">[26]</span> Isaac Gibbs &amp; Emmanuel Candès (2021). <em>Adaptive Conformal Inference Under Distribution Shift.</em> NeurIPS 2021.</div>
  <div class="ref-item"><span class="ref-num">[27]</span> Rafael Rafailov et al. (2023). <em>Direct Preference Optimization: Your Language Model is Secretly a Reward Model.</em> arXiv:2305.18290.</div>
</div>

<div class="law-callout" style="margin-top: 14pt; border-left-color: #C84214; background: #FAF8F6;">
  <div class="law-title" style="color: #C84214;">How to Cite This Technical Report</div>
  <pre style="margin: 3pt 0 0 0; font-family: 'IBM Plex Mono', monospace; font-size: 6.75pt; line-height: 1.38; color: #20242A; white-space: pre-wrap;">@techreport{{mossop2026businessworldmodel,
  title       = {{A Business World Model: Hierarchical Cybernetics, Surgical Blackwell NVFP4 Adaptation, and Verifier-Gated Continual Sleep for Enterprise Operations}},
  author      = {{Mossop, Philip}},
  institution = {{Pentatonic Labs}},
  year        = {{2026}},
  month       = {{December}},
  version     = {{1.0}},
  url         = {{https://github.com/Pentatonic-Labs/enterprise-cybernetics-bench}}
}}</pre>
</div>

</body>
</html>
"""


def build_pdf(out_pdf: Path = OUT_PDF) -> Path:
    chrome = find_chromium()
    out_pdf.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="pentatonic_paper_") as tmp:
        html_path = Path(tmp) / "business_world_model.html"
        html_path.write_text(HTML_TEMPLATE, encoding="utf-8")
        cmd = [
            str(chrome),
            "--headless=new",
            "--disable-gpu",
            "--no-sandbox",
            "--disable-dev-shm-usage",
            "--no-pdf-header-footer",
            f"--print-to-pdf={out_pdf}",
            html_path.as_uri(),
        ]
        proc = subprocess.run(cmd, capture_output=True, text=True, check=False)
        if proc.returncode != 0 or not out_pdf.is_file():
            raise RuntimeError(
                f"Chromium PDF build failed (rc={proc.returncode}): {proc.stderr.strip()}"
            )
    return out_pdf


def main() -> int:
    pdf_path = build_pdf()
    size_kb = pdf_path.stat().st_size / 1024.0
    print(f"Built {pdf_path} ({size_kb:.1f} KiB)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
