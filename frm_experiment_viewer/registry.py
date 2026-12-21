"""Structured Experiment 1-10 registry mapped by Subject, FERM/FRM Subtype, and UNLV Thesis Track.

Zero blind-vault metrics are stored or read anywhere in this module (0-bit blinding invariant).
Every experiment and spin-out repository links back to Atlas3DSS/frm-tools (FRM main repo)
and Atlas3DSS/unlv-masters-thesis.
"""

from __future__ import annotations

from typing import Any, Dict, List

FRM_MAIN_REPO = "https://github.com/Atlas3DSS/frm-tools"
UNLV_THESIS_REPO = "https://github.com/Atlas3DSS/unlv-masters-thesis"

THESIS_TRACKS: List[Dict[str, str]] = [
    {"id": "T01", "name": "01 Anthropology: Geertzian Topological Studies (FERM) -> 01A Linguistics (Gutenberg) | 01B The Arts (Plato) | 01C Embodied Kinesthetics", "method": "FERM", "subtype": "Geertzian Wrapper -> 01A Linguistics/Clicks | 01B Arts/Plato | 01C Sign/Dance/Ballet/Gymnastics/Micro-Movements"},
    {"id": "T02", "name": "02 Machine Learning & Systems", "method": "FRM", "subtype": "Deterministic Kernels, Sockets, State Beaming & Speculative Verification"},
    {"id": "T03", "name": "03 International Relations", "method": "FERM", "subtype": "Brine-Map Equilibria, IR Kaleidoscope & Transnational-Bloc Canary (IMF/ASEAN/Arab League/OPEC/SCO/GCC)"},
    {"id": "T04", "name": "04 Political Science & Policy", "method": "FERM", "subtype": "Statutory Reconciliation, Civic Kaleidoscope & Zero-LLM Constituent Verification"},
    {"id": "T05", "name": "05 Business & Microeconomics", "method": "FERM", "subtype": "Local-Context Capital, 4-8 Bit Variance Pump, Microfinance & NDA-Locked Commercial IP Boundary"},
    {"id": "T06", "name": "06 Falsification & Prior Updates", "method": "FRM", "subtype": "Hostile Kills, Confound Pruning & Negative Controls"},
    {"id": "T07", "name": "07 Mathematics (Minor Sub-Thesis)", "method": "FRM", "subtype": "Quotient-Manifold Conservation, Holonomy & Polytope Duality"},
]

SPINOUT_REPOS: List[Dict[str, str]] = [
    {"repo": "Atlas3DSS/frm-tools", "role": "FRM Main Repository (hub)", "track": "T06", "subtype": "FRM-Core-Gates-Ratchet", "status": "LIVE"},
    {"repo": "Atlas3DSS/frm-experiment-viewer", "role": "Localhost Exp 1-10 thesis viewer & inverse-nogood synthesizer", "track": "T06", "subtype": "FRM-Navigation-Polytope", "status": "LIVE"},
    {"repo": "Atlas3DSS/quotient-manifold-bridges", "role": "Prose-stripped minor math sub-thesis (Track 07)", "track": "T07", "subtype": "FRM-Quotient-Inequalities", "status": "LIVE"},
    {"repo": "Atlas3DSS/gutenbergs-slide-deck", "role": "27-voice multi-prior Bullion flat maps & TLPQ dials", "track": "T01", "subtype": "FERM-Local-FlatMap", "status": "LIVE"},
    {"repo": "Atlas3DSS/meredith-entropy-spec-draft", "role": "Zero-GPU O(1) disk Markov diffuser, entropy gate & paired Fleas", "track": "T02", "subtype": "FRM-Lossless-Spec-Draft", "status": "LIVE"},
    {"repo": "Atlas3DSS/sliding-window-kv-radon-nikodym", "role": "Exact min(W,L-j) & finite-tau exp decay KV scoring", "track": "T02", "subtype": "FRM-Measure-KV-Eviction", "status": "LIVE"},
    {"repo": "Atlas3DSS/local-tangent-procrustes-hub", "role": "2.125 KB O(k) Procrustes O(M) hub collar & holonomy audit", "track": "T07", "subtype": "FRM-Gauge-Transition", "status": "LIVE"},
    {"repo": "Atlas3DSS/atlas-nogood-hypergraph", "role": "669-record nogood hypergraph percolation vs rewired nulls", "track": "T06", "subtype": "FRM-Nogood-Percolation", "status": "LIVE"},
    {"repo": "Atlas3DSS/atlas-sacred-wuu-kv-falsifier", "role": "92-arm D4/E8/PVQ/Cube-Map KV geometry falsifier", "track": "T02", "subtype": "FRM-Geometry-Falsifier", "status": "LIVE"},
    {"repo": "Atlas3DSS/gutenbergs-manifold", "role": "Lossless H(Z|X)=0 manifold-aware tokenizer", "track": "T02", "subtype": "FRM-Bijective-Tokenizer", "status": "LIVE"},
    {"repo": "Atlas3DSS/monkey-fleas", "role": "Plank-scale entropy gating, rANS & Q16.32 EF heads", "track": "T02", "subtype": "FRM-Micromachine", "status": "LIVE"},
    {"repo": "Atlas3DSS/enclosure-bullshit-tunnel", "role": "DPI / flat-map collapse falsifier + Lean 4", "track": "T05", "subtype": "FERM-Enclosure-Audit", "status": "LIVE"},
    {"repo": "Atlas3DSS/platos-toolkit", "role": "Atomic geometry, acoustics, routing & folklore workbench", "track": "T01", "subtype": "FERM-Atomic-Workbench", "status": "LIVE"},
    {"repo": "Atlas3DSS/ferm-falsified-bundles", "role": "Intermediate falsified and partial research bundles", "track": "T06", "subtype": "FERM-Falsified-Archive", "status": "LIVE"},
    {"repo": "Atlas3DSS/platos-kaleidoscope", "role": "Plain-English 4-era pre-1925 parallel-text dip-stick & Kaleidoscope hub", "track": "T01", "subtype": "FERM-MultiEra-Kaleidoscope", "status": "LIVE"},
    {"repo": "Atlas3DSS/era-01-cuneiform-bronze", "role": "Era 01 (~3000-1000 BCE) Cuneiform/Bronze lacuna horizon", "track": "T01", "subtype": "FERM-Era01-Bronze", "status": "LIVE"},
    {"repo": "Atlas3DSS/era-02-axial-classical", "role": "Era 02 (~1000 BCE-1 CE) Axial 6-witness Odyssey & Kaleidoscope prior", "track": "T01", "subtype": "FERM-Era02-Axial", "status": "LIVE"},
    {"repo": "Atlas3DSS/era-03-manuscript-codex", "role": "Era 03 (~1-1450 CE) Manuscript stemmata (Bible <=KJV, Quran, Sutras)", "track": "T01", "subtype": "FERM-Era03-Codex", "status": "LIVE"},
    {"repo": "Atlas3DSS/era-04-gutenberg-print-horizon", "role": "Era 04 (1450-1925 CE) Two-sided Gutenberg cone & INT4/INT3 dip-stick", "track": "T07", "subtype": "FRM-Era04-GutenbergCone", "status": "LIVE"},
]

EXPERIMENTS: List[Dict[str, Any]] = [
    {
        "id": "EXP1",
        "title": "Exp 1: Sealed Baseline Anchor & 3-Tier Determinism",
        "subject": "Frozen 4B/27B Determinism & Multilingual Socket Calibration",
        "method": "FRM",
        "ferm_subtype": "FRM-Deterministic-Baseline",
        "tracks": ["T02", "T06"],
        "status": "SEALED_BLIND_PLUS_PUBLIC_G0",
        "blind_lock": True,
        "what": "Establishes the frozen vanilla baseline anchor and 3-tier bit-exact VRAM==RAM==NVMe parity across PyTorch and native C++/CUDA sm_70/sm_89 atlas-ingine.",
        "why": "Without bit-exact determinism across tiers and architectures, downstream deltas cannot separate signal from kernel drift.",
        "how": "Pin 57 post-cutoff Dec 2026 documents, compare PyTorch vs native atlas-ingine, and audit V2 multilingual-balanced MLP-I sockets.",
        "where_it_fell_out": "English-only G1 socket calibration degraded 12 non-English languages 4x-6x (+0.0819 bpb); unpermuted Braille tile masks and 0.8B tail cleaving failed.",
        "what_i_dont_know_yet": [
            "[00] Sealed Exp 1 confirmatory reserve stays cryptographically locked (0 bits opened) until explicit Owner Unblind GO.",
            "[00] Whether 0-ULP cross-arch parity holds on Blackwell FP4/NVFP4 fused kernels."
        ],
        "belnap": {
            "10_verified": [
                "Qwen3.5-4B RTX 3090 (1.206869 bpb) matches native V100 atlas-ingine (1.206895, 70.72 tok/s = 3.17x, 3/3 VRAM==RAM==NVMe SHA d5aa8819).",
                "Native CUDA G1 MLP-I sockets: 0-ULP sm_70/sm_89 parity, 32/32 compute-sanitizer clean (att-cbf56a20); V2 balanced socket map cut 16-lang penalty 3.0x (att-5b6829a0)."
            ],
            "01_falsified": [
                "English-only G1 socket calibration (+0.0819 bpb on 12 non-English langs).",
                "Unpermuted Braille tile masks and 0.8B tail cleaving."
            ],
            "00_unknown": ["Sealed Exp 1 blind reserve (0 bits exposed)."],
            "11_tensions": ["Dense vs Cleaved MoE dyad VRAM vs bpb tradeoff (8.85 GiB LRU MoE -0.1104 bpb vs 4B)."]
        },
        "receipts": ["att-cbf56a20", "att-5b6829a0", "att-9ebeaecb", "att-aa530324"],
        "repos": [FRM_MAIN_REPO, UNLV_THESIS_REPO, "https://github.com/Atlas3DSS/atlas-ingine"]
    },
    {
        "id": "EXP2",
        "title": "Exp 2: Sealed Baseline Dyad & Hybrid NVMe State Beaming",
        "subject": "Zero-Prefix-FLOP Hybrid KV + GatedDeltaNet Beaming",
        "method": "FRM",
        "ferm_subtype": "FRM-State-Beaming",
        "tracks": ["T02", "T06"],
        "status": "SEALED_BLIND_PLUS_PUBLIC_BEAM",
        "blind_lock": True,
        "what": "Tests zero-prefix-FLOP NVMe state beaming (Q4 TOCK KV + O(1) Q8 GDN) across single-fact, multi-hop, rival-chain, live-revision, and 4K-context prose regimes.",
        "why": "Disk-resident memory cannot replace in-weight hoarding unless hybrid recurrent+attention states beam cleanly without multi-entity collapse.",
        "how": "Serialize Q4 TOCK + Q8 GDN states per slab, beam off NVMe, and verify exact recall, live 28-token contradiction revision, and RoPE offset invariance 0..32,768.",
        "where_it_fell_out": "TOCK-only multi-hop collapsed under rival chains (33%-46%); naive linear GDN summation collapsed (8%-25%); LATE_12 (12.5%) and UPPER_16 (16.7%) GDN subsets failed; duplicate sink stripping did not rescue identical-schema collisions.",
        "what_i_dont_know_yet": [
            "[00] Sealed Exp 2 confirmatory reserve stays locked (0 bits opened).",
            "[00] Exact algebraic merge operator for combining two disjoint GDN slabs without prefix replay."
        ],
        "belnap": {
            "10_verified": [
                "Full Hybrid Beaming (12.75 MB Q8 GDN + Q4 TOCK): 98.90% Dec 2026 prose bpb, 100% (24/24) Packed K=4/8/16 (12.23x), 37.475x at L=4,090 (att-dca49af5).",
                "EARLY_12_GDN (6.375 MB) keeps 100% K=16; 28-tok live revision hits 100% NEW_CODE; RoPE offset invariant to 4e-6 nats across 0..32,768 (att-a9142f2e)."
            ],
            "01_falsified": [
                "TOCK-only multi-hop under rival chains (33.3%-45.8%, att-0d3da734).",
                "Naive linear GDN state summation (8.3%-25.0%, att-39524e85)."
            ],
            "00_unknown": ["Sealed Exp 2 blind reserve (0 bits exposed).", "Disjoint GDN slab merge without prefix replay."],
            "11_tensions": ["Q8 GDN fidelity vs Q4 GDN live-revision agility (100% vs 93.75%)."]
        },
        "receipts": ["att-39524e85", "att-be724c9b", "att-dca49af5", "att-a9142f2e", "att-0d3da734"],
        "repos": [FRM_MAIN_REPO, UNLV_THESIS_REPO]
    },
    {
        "id": "EXP3",
        "title": "Exp 3: Fragility Masks, Confound Kills & Sliding-Window KV Measure",
        "subject": "Internal Probe Confounds, Zero-Oracle Repulsion & Causal KV Exposure",
        "method": "FRM",
        "ferm_subtype": "FRM-Confound-Pruning-Measure",
        "tracks": ["T02", "T06", "T07"],
        "status": "PUBLIC_VERIFIED_WITH_BLIND_SEALS",
        "blind_lock": True,
        "what": "Audits read-only probes, zero-oracle in-layer repulsion, 92-arm KV geometry, and sliding-window Radon-Nikodym / exponential-decay exposure scoring.",
        "why": "Kills deceptive prompt-confounded signals and unclipped measure bugs before they pollute downstream architectures.",
        "how": "Run identical-template nulls, 92-arm KV geometry sweeps, and Gemma-4-E4B-it W=512 sliding-window eviction tests (`min(W,L-j)` and finite-`tau` exponential decay).",
        "where_it_fell_out": "144 B bitmask probe collapsed 1.000 -> 0.502 on identical-template 3d x 3d math; Anti-Hebbian -C scored 0.0% recovery; Gnomonic Cube-Map, enclosed-mall anchor eviction, and naive D_j/(L-j) sliding-window scoring all failed.",
        "what_i_dont_know_yet": [
            "[00] EXP3S / Fold-3 blind lanes remain strictly sealed (0 bits opened).",
            "[00] Whether optimal decay constant tau* scales linearly with window W across other sliding-window architectures."
        ],
        "belnap": {
            "10_verified": [
                "SWKV min(W,L-j) Fix (att-5937c7d4, 3/3 PASS): cut Gemma-4 reverse-recency skew -72.37% (2.79x->1.50x), cut NLL -0.14471 nats (10/12 docs), 0.000000 diff on 7 full layers.",
                "A4 Exponential Decay (Blackwell, att-12640f87): tau=32 exp(-(t-j)/32) hit 5.69835 NLL, beating uniform min(W,L-j) (5.74298) by an extra -0.04463 nats (-0.16558 vs naive 5.86393).",
                "Strip-Mall PVS Direct Bay 25% KV hit 43.8% Hybrid (+34.4 pp) & 31.2% Pure-TOCK (p=0.0391); raw 24-Cell beat Hadamard+4-Cube 16/16 docs; Hadamard+E8 cut b=2 MSE -15.32%."
            ],
            "01_falsified": [
                "144 B mask-XOR bluff probe (AUROC 0.502 chance, att-559a1337).",
                "Zero-oracle Anti-Hebbian -C (0.0% recovery, att-f0c246d0).",
                "Naive D_j/(L-j) on sliding windows (2.79x skew), Gnomonic Cube-Map, enclosed-mall anchor eviction."
            ],
            "00_unknown": ["EXP3S / Fold-3 blind reserves (0 bits exposed).", "Scaling law of tau*(W) across non-Gemma sliding-window models."],
            "11_tensions": ["Parameter-free uniform min(W,L-j) vs sharper finite-tau kernel (tau=32 wins -0.045 nats)."]
        },
        "receipts": ["att-559a1337", "att-f0c246d0", "att-7726e764", "att-efaa49f5", "att-bb08e441", "att-5937c7d4", "att-12640f87"],
        "repos": [FRM_MAIN_REPO, "https://github.com/Atlas3DSS/atlas-sacred-wuu-kv-falsifier", "https://github.com/Atlas3DSS/sliding-window-kv-radon-nikodym", "https://github.com/Atlas3DSS/quotient-manifold-bridges"]
    },
    {
        "id": "EXP4",
        "title": "Exp 4: Bounded-Airlock Stack (Phase 1) [SEALED BLIND]",
        "subject": "Confirmatory Airlock Enforcement & Hub Verification",
        "method": "FRM",
        "ferm_subtype": "FRM-Bounded-Airlock-Phase1",
        "tracks": ["T02", "T04", "T06"],
        "status": "SEALED_BLIND_0_BITS",
        "blind_lock": True,
        "what": "First stage of the bounded-airlock confirmatory evaluation stack (strictly blinded; 0 unblinded metrics exposed).",
        "why": "Prevents researcher leakage and enforces fail-closed cryptographic handoffs across projects.",
        "how": "Immutable sealed blind vault paired with live 3-hook hub airlock enforcement (`atlas-airlock-preflight`, 35/35 + 39/39 tests PASS).",
        "where_it_fell_out": "Zero blind metrics read. Independent 24h RCA plugged 3 airlock delivery/mutation/escalation gaps (att-ec703a08, att-f32e021e).",
        "what_i_dont_know_yet": ["[00] Entire confirmatory evaluation outcome of Exp 4 (STRICTLY SEALED BLIND - 0 bits opened)."],
        "belnap": {
            "10_verified": ["atlas-airlock-preflight CLI + 3 Switchboard hub airlock hooks LIVE (att-ec703a08, att-f32e021e, 39/39 + 35/35 tests PASS)."],
            "01_falsified": ["Untyped cross-project ACKs and post-test mutable SHA drift (now fail-closed blocked)."],
            "00_unknown": ["Exp 4 blind vault evaluation metrics (0 bits exposed; awaits Owner Unblind GO)."],
            "11_tensions": ["Strict 1:1 PREREG enforcement vs multi-arm per-file layouts (resolved via study-bundle JSONs)."]
        },
        "receipts": ["att-ec703a08", "att-f32e021e"],
        "repos": [FRM_MAIN_REPO, UNLV_THESIS_REPO]
    },
    {
        "id": "EXP5",
        "title": "Exp 5: Bounded-Airlock Stack (Phase 2) & Primitive Gauntlets [SEALED BLIND]",
        "subject": "Geomech/Topology & Traffic-Flow Primitive Selection + Blind Phase 2",
        "method": "FRM",
        "ferm_subtype": "FRM-Primitive-Gauntlet-Airlock",
        "tracks": ["T02", "T05", "T06"],
        "status": "SEALED_BLIND_0_BITS",
        "blind_lock": True,
        "what": "Second bounded-airlock confirmatory stage (0 bits opened), paired with pre-registered public geomech/topology (4/8 survivors) and traffic-flow (3 survivors) gauntlets.",
        "why": "Filters speculative domain analogies ruthlessly so only empirically surviving primitives enter system orchestration.",
        "how": "Evaluate all candidate primitives against matched null controls on the 669-record nogood corpus while keeping Exp 5 blind reserve sealed.",
        "where_it_fell_out": "Falsified Terzaghi (-0.130 AUC), H1 hollow cycles (0.964x), RSF minimax, inter-layer-only shear, LWR T1, Stern T2, and Daganzo T3; parked T1-V2 in Brine Pool (-58.0% vs -60% p99 gate).",
        "what_i_dont_know_yet": ["[00] Entire confirmatory evaluation outcome of Exp 5 (STRICTLY SEALED BLIND - 0 bits opened)."],
        "belnap": {
            "10_verified": [
                "Geomech/topo survivors (att-e96b30a1): Sperner 5.18x, k-Core Corona 2.76x-3.55x, Cook-Gordon -69.9% FP kills, Deborah 0 false reconciles.",
                "Traffic survivors (att-ba6dde49): Braess LOLO 15/15+5/5, String-Stability Gain Switch +29.5 pp, O(1) VL Hash 8.65x ops on decode."
            ],
            "01_falsified": ["Terzaghi, H1 hollow cycles, RSF minimax, inter-layer-only shear, LWR T1, Stern T2, Daganzo T3."],
            "00_unknown": ["Exp 5 blind vault evaluation metrics (0 bits exposed; awaits Owner Unblind GO)."],
            "11_tensions": ["T1-V2 Brine Pool (+31.2% throughput vs -58.0% < -60% p99 gate)."]
        },
        "receipts": ["att-e96b30a1", "att-1e21e646", "att-ba6dde49"],
        "repos": [FRM_MAIN_REPO, "https://github.com/Atlas3DSS/atlas-geomech-topo-primitives", "https://github.com/Atlas3DSS/atlas-traffic-flow-primitives"]
    },
    {
        "id": "EXP6",
        "title": "Exp 6: Bounded-Airlock FP32-4096, Fit-Pilot & Bijective Tokenization [SEALED BLIND]",
        "subject": "FP32-4096 Confirmatory Reserve & Blackwell Gutenberg V4 Fused B=1 Knee",
        "method": "FRM",
        "ferm_subtype": "FRM-HighPrecision-Tokenizer-Airlock",
        "tracks": ["T02", "T06", "T07"],
        "status": "SEALED_BLIND_0_BITS",
        "blind_lock": True,
        "what": "Pairs the strictly sealed FP32-4096 fit-pilot reserve (0 bits opened) with public Blackwell live-silicon validation of lossless H(Z|X)=0 manifold-aware tokenization (`Gutenberg V4`).",
        "why": "Checks whether low-precision empirical wins hold at FP32-4096 and whether lossless bijective tokenization beats flat BPE on real CUDA-Graph batch-1 decode.",
        "how": "Keep Exp 6 fit-pilot unopened until Owner `UNBLIND FIT-PILOT GO`; run 124M/98M Blackwell CUDA-Graph B=1 twins comparing Flat 50K vs GUT-V4 50K and 16K.",
        "where_it_fell_out": "Gutenberg V4 50K missed nor<1.5% (2.804%) and ms/B parity (0.29248 vs 0.27857 ms/B = +5.0%); Stage 2 killed 8x8 pixel-DCT glyph prior and 5->4 heuristic draft pruning (-32.92 pp).",
        "what_i_dont_know_yet": [
            "[00] Exp 6 fit-pilot & FP32-4096 blind metrics (STRICTLY SEALED BLIND - awaits Owner UNBLIND FIT-PILOT GO).",
            "[00] Whether a custom fused Triton/CUDA multi-head kernel closes GUT-V4's +5.0% ms/B gap on 50K."
        ],
        "belnap": {
            "10_verified": [
                "Gutenberg V4 Blackwell (att-5d27a318, 2/4 PASS): GUT-V4 16K (97.8M) beat Flat 50K (123.6M) on FineWeb (-0.0233 bpb), OOD (-0.1304 bpb), INT4 drop (0.00249), and CUDA-Graph B=1 ms/tok (1.587 vs 1.663 ms/tok = 630 vs 601 tok/s, match=True)."
            ],
            "01_falsified": [
                "Gutenberg V4 V4_K1/K2 FLOP (50K nor=2.804%, 0.29248 vs 0.27857 ms/B).",
                "8x8 pixel-DCT glyph prior (89.16% cross-font mismatch) and 5->4 heuristic pruning."
            ],
            "00_unknown": ["Exp 6 fit-pilot & FP32-4096 blind vaults (0 bits exposed)."],
            "11_tensions": ["16K vocab wins FineWeb bpb, OOD (-0.1304), and ms/tok (630 tok/s), but lower B/tok (4.92 vs 5.97) raises ms/B."]
        },
        "receipts": ["att-5d27a318", "att-7d96b3a2", "att-94ab93f1"],
        "repos": [FRM_MAIN_REPO, "https://github.com/Atlas3DSS/gutenbergs-manifold", "https://github.com/Atlas3DSS/quotient-manifold-bridges"]
    },
    {
        "id": "EXP7",
        "title": "Exp 7: Brine Maps (IR/PoliSci) & Cross-Cultural Multi-Prior Flat Maps",
        "subject": "FERM Multi-Prior Flat Maps, 6-Model 13-Lang Universality & Brine Maps",
        "method": "FERM",
        "ferm_subtype": "FERM-Stratified-FlatMaps-Brine",
        "tracks": ["T01", "T03", "T04", "T05", "T06", "T07"],
        "status": "7_OF_8_SEALED_BLIND_PLUS_PUBLIC_PILLARS",
        "blind_lock": True,
        "what": "Tests stratified local flat maps and Belnap `[00]/[10]/[11]` domain audits across human corpora (7/8 IR/PoliSci Brine Maps sealed blind, Folklore Atlas-8, Enclosure Bullshit Tunnel, Radiocarbon/Paleo/Paleoart PVFTs, Gutenberg's Slide Deck, 6-model 13-lang universality, and high-rank simplex stress).",
        "why": "Single global averages erase non-Western traditions (`Propp-31`/`Campbell-17` score 0% on Kishotenketsu/Qasida) and collapse human voice diversity.",
        "how": "Run 27 pre-1925 global voices, 51,962 x 13 orthogonal languages across 6 models / 3 AI labs, 36/36 Anti-Vulcan diagonal audits, and simplex conservation stress across ranks r=1..16.",
        "where_it_fell_out": "Constant d <= 4 partition wall was falsified at N=99,493 in favor of Stone's d*(N)=floor(log2(N/n_0)); unnormalized multi-Flea stacking exploded at K=2..3 (+12.63 nats); high-rank r >= 8 overfits even under 1/K simplex averaging (+0.1727 at r=8, +0.4696 at r=16 vs -0.0915 at r=2, att-12640f87).",
        "what_i_dont_know_yet": [
            "[00] 7/8 Brine Maps IR/PoliSci blind vaults (PREREG 02..08) remain strictly sealed (0 bits opened).",
            "[00] A3 analytical derivation of the 1-bit leaf-floor shift (n_0=12.5 for 0.75B-4.2B -> 25.0 for 7.6B-8.2B).",
            "[00] Orthogonal Parallel-Text Manifold pH Dip-Stick across 7 global ancient canons (Odyssey, Bible <=KJV 1611 + at most 1978 1st-ed NIV locally, Quran, Buddhist multi-branch Pali/Sanskrit/Chinese/Tibetan canons, Bhagavad Gita, I Ching 64-hexagram, and oldest written texts e.g. Gilgamesh/Tao Te Ching/Rigveda): strictly ancient source + pre-1925 philological/literary orthogonal translations (ZERO 1970s New-Age/Alan-Watts-era paraphrases, ZERO 1980s+ churn/backlash, ZERO televangelists, ZERO modern swamis, ZERO nationalist fusion rewrites, ZERO face-on-cover celebrity editions) holding semantic content 100% constant to measure pure register/era/language curvature and quantization drift."
        ],
        "belnap": {
            "10_verified": [
                "6/6 models across 3 labs (Alibaba, Meta, Google) on 51,962 x 13 languages: peak global gain at exact d=4, 1-bit leaf shift n_0=12.5->25.0 (att-d13c0520).",
                "30/30 single-word horizons <=4 (med=3.0) & 36/36 Anti-Vulcan diagonal wins across 3 families (att-4dafad4d, att-7faaebf2).",
                "Simplex routing w_k=1/K beat base 12/12 through K=12 at r=1,2 and stayed net-negative through r=4 (-0.0176); even at r=16 it still beat K=1 (+0.4696 vs +1.0977) and raw sum (+13.1338, att-12640f87).",
                "Four-Era Human Text Strata & Kaleidoscope Prior (att-3aecfa91, 7/11 PASS, 4 models): 6-witness Odyssey Kaleidoscope beat single witness 4/4 (+6.4 to +11.9 pp); matched-N=36 multi-era calibration beat every single era (26.94% vs 16.67% = 1.62x); Douay 1582 closer to Vulgate than KJV 1611 on 4/4; two-sided Gutenberg cone monotonic 4/4.",
                "FERM Zero-LLM Voice Exit Interview Protocol (4 non-leading preset questions via wearable smart glasses Mouth+Ears + classical NLP) specified in UNLV Track 01."
            ],
            "01_falsified": [
                "Constant sample-independent d <= 4 ceiling (att-9086272b).",
                "Unnormalized multi-Flea stacking (K_cliff=2..3, +12.63 to +18.41 nats).",
                "High-rank r>=8 unregularized adapters even under simplex averaging (att-12640f87: r=8 +0.1727, r=16 +0.4696).",
                "Zero-shot cross-era k=64 transfer dropped to 23.1%-27.6% and 0.8B->monolith era routing flatlined at 51.45% (att-3aecfa91, confirming per-era local charts)."
            ],
            "00_unknown": ["7/8 Brine Maps blind vaults (0 bits exposed).", "A3 closed-form n_0(d_int, D, alpha)."],
            "11_tensions": ["H5 escrow negative control (99.91% preserved under 5-yr escrow) bounds overbroad enclosure claims."]
        },
        "receipts": ["att-d13c0520", "att-7faaebf2", "att-4dafad4d", "att-9086272b", "att-998711ef", "att-f0900c06", "att-12640f87", "att-3aecfa91"],
        "repos": [FRM_MAIN_REPO, "https://github.com/Atlas3DSS/platos-kaleidoscope", "https://github.com/Atlas3DSS/gutenbergs-slide-deck", "https://github.com/Atlas3DSS/enclosure-bullshit-tunnel", "https://github.com/Atlas3DSS/monkey-digest"]
    },
    {
        "id": "EXP8",
        "title": "Exp 8: Acoustic Physics, Wald Critical-Set Audio & Intra-Layer Quant",
        "subject": "OHC Prosody, Atlas Ears V3 Wald Critical Set & LLM Intra-Layer Quant",
        "method": "FRM",
        "ferm_subtype": "FRM-Wald-Critical-Precision",
        "tracks": ["T01", "T02", "T06", "T07"],
        "status": "PUBLIC_AUDIO_PLUS_BLIND_RESERVE",
        "blind_lock": True,
        "what": "Tests patent-free acoustic physics, OHC SO(4) prosody steering, Wald critical-set mixed precision in audio (`Atlas Ears V3` vs Whisper), and intra-layer FPGA-style tile quantization in LLMs, plus sealed Exp 8 confirmation reserves.",
        "why": "Tests Bridge 5 (Wald selective armor): separating the thin sharp ends that need FP32 from the middle bulk that tolerates aggressive low-bit quantization.",
        "how": "Run 12-block BF16->FP32 ablation on Atlas Ears V3 (RTX 3090) and matched-bpw 3.0/3.5 intra-layer sensitivity-sorted tile quantization + r=2 INT4 Flea repair on Qwen3.5-4B & Llama-3-3B.",
        "where_it_fell_out": "Pure BF16 decision heads dropped abstain to 68/80 (V2); naive 75%-2-bit intra-layer LLM quantization LOST to uniform 3-bit on both Qwen3.5-4B (3.7350 vs 3.5676) and Llama-3-3B (4.1289 vs 3.8033) due to the convex 2-bit MSE cliff (att-45ad48a3).",
        "what_i_dont_know_yet": [
            "[00] Exp 8 blind confirmation reserves remain strictly sealed (0 bits opened).",
            "[00] Whether a 3-bit-floor intra-layer schedule (3/4/6-bit, zero 2-bit cliff) beats uniform 3.5-bit without Fleas.",
            "[00] Cross-modality replication of Wald critical-set quantization on DiT/ViT diffusion and music/TTS trunks."
        ],
        "belnap": {
            "10_verified": [
                "Exp 8 Stage 2 OHC Prosody: +6.359 semitone unseen-speaker steering across 12/12 speakers (p=0.000244, att-39c1db32).",
                "Audio Wald A8 closure (att-45ad48a3, att-1f3dfbfe): 0.28% FP32 frontend/boundary heads (181.0 MB = 0.324x Whisper, 9.47x speedup, 0/80 CTC hallucinations, EN g=0.942) matches 100% FP32 (210.9 MB) identically at 74/80 abstain across all 12 Conformer blocks -> 0% BF16 trunk loss.",
                "Adding a 168 KB r=2 INT4 Flea repaired 53.2% of quantization loss on Llama-3-3B and beat uniform 3-bit (3.7799 < 3.8033; 3.6891 at 3.5 bpw)."
            ],
            "01_falsified": [
                "Pure BF16 decision heads (68/80 abstain, att-e269b483).",
                "Naive 75%-2-bit intra-layer LLM tile schedule (att-45ad48a3: lost to uniform 3-bit on both Qwen3.5-4B and Llama-3-3B)."
            ],
            "00_unknown": ["Exp 8 blind confirmation reserves (0 bits exposed).", "3/4/6-bit intra-layer FPGA schedule and DiT/ViT diffusion replication."],
            "11_tensions": ["bn_in Flea cut PER -38.3 pp (0.8869->0.5041) with flat AFED-g (0.7651->0.7642)."]
        },
        "receipts": ["att-39c1db32", "att-1f3dfbfe", "att-45ad48a3", "att-e269b483"],
        "repos": [FRM_MAIN_REPO, "https://github.com/Atlas3DSS/platos-toolkit", "https://github.com/Atlas3DSS/quotient-manifold-bridges"]
    },
    {
        "id": "EXP9",
        "title": "Exp 9: Nogood Percolation, O(k) Hub Holonomy & Entropy-Gated Meredith Drafting",
        "subject": "Cross-Family Local-Tangent O(M) Hub Collars & Zero-GPU Exhaust Speculation",
        "method": "FRM",
        "ferm_subtype": "FRM-Hypergraph-Gauge-Speculation",
        "tracks": ["T02", "T06", "T07"],
        "status": "PUBLIC_BRIDGES_PLUS_BLIND_QUEUE",
        "blind_lock": True,
        "what": "Tests nogood hypergraph percolation (669 nogoods + 87 EXP9 seam clauses), 4-model cycle holonomy & O(M) hub composition (`A1/A2/A9`), and paired-Flea + entropy-gated zero-GPU Meredith Markov drafting (`A7`).",
        "why": "Completes the 1..9 component stack: proves O(M) 2.125 KB hub transitions across families, exposes the exact A1 OOD curvature wall, and delivers 1.24x-1.82x lossless bit-exact KV-cached speedups at zero draft GPU cost.",
        "how": "Measure 3-cycle/4-cycle holonomy H and hub-vs-direct retention across 4 models / 3 families + Gemma-4 sliding window, and run paired 4B+0.8B Fleas + online entropy-gated disk Markov across 3 entropy tiers.",
        "where_it_fell_out": "Global Wikipedia Ridge collars failed 0/4 (att-cd293667); out-of-neighborhood emotion->abstract words exposed real local curvature (91.0% -> 65.28%, att-6f531e65); Python 0.8B GPU drafting slowed KV decode (0.42x-0.55x); unilateral drafter Flea dropped alpha (0.625->0.473, reversed 6/6 by paired Fleas in att-1a160369).",
        "what_i_dont_know_yet": [
            "[00] Queued blind suites (ERGO-1T, FRONTIER-7BENCH, blind holdout) remain untouched (0 bits opened).",
            "[00] Whether local-tangent + simplex live logit steering fixes CB4's 0/12 blind residual injection failure.",
            "[00] Sparse MoE (OLMoE / Qwen3.5-35B-A3B) inclusion in the 2.125 KB O(k) hub (OLMoE weights were previously evicted on V100 host)."
        ],
        "belnap": {
            "10_verified": [
                "O(M) Hub Composition PASS (att-6f531e65): composing A->Hub->C retained 97.1% at k=64 (2.125 KB, H3=0.480) and 100.0% at k=128 (8.25 KB, all12=95.8%) of direct O(M^2) edges across 4 models / 3 families.",
                "Gemma-4 5:1 Sliding Window <-> Qwen3.5-4B GatedDeltaNet bridge hit symmetric 9/12 (75%, 0 INT4 drop) at k=128 (8.25 KB, att-12640f87).",
                "Meredith Paired + A7 Entropy Gate (att-1a160369): Paired 4B+0.8B Fleas beat unilateral on 6/6 authors; zero-GPU O(1) disk Markov beat naked KV 4B 6/6 bit-exact across ALL 3 streams (1.544x low-H, 1.242x prose, 1.821x loop; gated ME3 PASS 1.205x-1.637x).",
                "Nogood hypergraph percolation R^2=0.992, 2.74x EXP9 seam return, 3-way motif clustering z=+11.06/+52.40 (att-4e3a1a0b)."
            ],
            "01_falsified": [
                "Global cross-family linear collar (0/4, att-cd293667).",
                "A1 single-chart global semantic generalization (emotion->abstract OOD words dropped 91.0% -> 65.28%, proving multi-chart atlas necessity, att-6f531e65).",
                "Python 0.8B draft wallclock speedup & unilateral drafter Flea (att-d28ac80c)."
            ],
            "00_unknown": [
                "Queued blind suites (ERGO-1T, FRONTIER-7BENCH, blind holdout; 0 bits opened).",
                "Local-tangent + simplex live logit steering (CB4 fix).",
                "Sparse MoE (Qwen3.5-35B-A3B / OLMoE) inclusion in the O(k) hub."
            ],
            "11_tensions": [
                "Non-zero tail holonomy (H3=0.48-0.59) coexists with 97%-100% dominant-subspace hub retention."
            ]
        },
        "receipts": ["att-6f531e65", "att-1a160369", "att-12640f87", "att-6ff712f3", "att-d28ac80c", "att-cd293667", "att-4e3a1a0b"],
        "repos": [FRM_MAIN_REPO, "https://github.com/Atlas3DSS/local-tangent-procrustes-hub", "https://github.com/Atlas3DSS/meredith-entropy-spec-draft", "https://github.com/Atlas3DSS/quotient-manifold-bridges"]
    },
    {
        "id": "EXP10",
        "title": "Exp 10: Integrated 4+1 Quotient Host & Inverse-Nogood Synthesis",
        "subject": "Full Closed-Loop 4+1 Host Architecture Synthesized Inside Surviving Polytope",
        "method": "FRM",
        "ferm_subtype": "FRM-Inverse-Polytope-Host",
        "tracks": ["T01", "T02", "T06", "T07"],
        "status": "SEALED_5_OF_6_PASS",
        "blind_lock": False,
        "what": "Verified the synthesized 4+1 Quotient-Manifold Host (GEO-EXP10-A/B/C/D vs GEO-DEAD-CONTROL) on live Quincy V100 and Blackwell PRO 6000 silicon across 3 parallel arms: norm-conserved cross-family steering (X10_G1/G4a), >=3-bit-floor 3/4/6 FPGA + Weyl A2/D4 lattice quantization (X10_G2a/G2b), and integrated 4+1 closed loop (X10_G3/G4b).",
        "why": "Experiments 1..9 isolated individual walls and additive pairs; Experiment 10 tested whether the Inverse-Nogood Polytope survivors actually close CB4's 0/12 failure, fix A8's 2-bit cliff, beat scalar 3-bit with lattice tubes, and dominate GEO-DEAD-CONTROL.",
        "how": "Froze PREREG_EXP10_4PLUS1_QUOTIENT_HOST_01.json (0444) and ran 3 parallel arms: Arm A (Quincy V100: Qwen3.5-4B -> Llama-3-3B steering + 4+1 loop), Arm B (Quincy V100: 3/4/6 FPGA + Weyl A2 3.000 bpw + Conway-Sloane D4 2.920 bpw on Qwen3.5-4B & Llama-3-3B), Arm C (Blackwell PRO 6000: 5:1 sliding Gemma-4-E4B <-> GatedDeltaNet Qwen3.5-4B steering + GEO-EXP10-C vs dead).",
        "where_it_fell_out": "5/6 PASS (att-dae0adc1): X10_G1 PASS closed CB4 (0/12 -> 7/12 beat base, 9/12 off-diag, 83x smaller shock at L27, max_norm_drift=3.1e-5); X10_G2a PASS (>=3-bit floor 3/4/6 FPGA + r=2 Flea beat full FP16 at 3.25 bpw: 3.48048 vs 3.49928); X10_G2b PASS (Weyl A2 3.000 bpw cut 3-bit error -40.3% Qwen3.5 / -47.5% Llama-3; D4 2.920 bpw cut -35.3% Llama-3); X10_G4a PASS (net-negative zero-shot steering BOTH directions Gemma-4 <-> Qwen3.5 at k=128 8.25 KB INT4: -0.00066 & -0.00630 vs +0.05483 & +0.52558 CB4); X10_G4b PASS (GEO-EXP10-C 4.152 vs dead 5.523, tau=32 SW-KV 5.897 vs naive 6.121). Honest X10_G3 FLOP: crushed dead control (-0.098 vs +5.035 at K=4, 24/24 Disk VL exact, 6/6 bit-exact decode, 2.079x structured), but unseeded Meredith recycler slowed prose (0.749x) & high-H (0.676x).",
        "what_i_dont_know_yet": [
            "[00] Whether native C++/CUDA atlas-ingine fused kernels close BOTH Gutenberg V4's +5.0% ms/B gap AND Meredith rollback overhead.",
            "[00] Whether fit-seeded Meredith recycling restores >=1.15x prose speedup inside the live 4+1 closed loop with active simplex r=2 Fleas.",
            "[00] Owner decisions on remaining open doc-drift PRs (`platos-toolkit#2`, `enclosure-bullshit-tunnel#1`, `monkey-fleas#3`), BARD `frm-tools` `refactor/t1-true-atomics` merge, and held blind vaults (`Exp 1/2`, `Exp 4/5/6`, `Exp 7`, `Exp 8`, `Exp 9`, `ERGO-1T`, `FRONTIER-7BENCH`)."
        ],
        "belnap": {
            "10_verified": [
                "X10_G1 & X10_G4a PASS: Norm-conserved spherical k=64/128 O(k) INT4 steering closed CB4 (0/12 -> 7/12) and achieved net-negative zero-shot steering both ways between 5:1 sliding Gemma-4-E4B and GatedDeltaNet Qwen3.5-4B.",
                "X10_G2a & X10_G2b PASS: >=3-bit floor 3/4/6 FPGA + r=2 Flea beat FP16 at 3.25 bpw; Weyl A2 3.000 bpw cut scalar 3-bit error -40.3% to -47.5%; D4 beat scalar 3-bit at 2.920 bpw.",
                "X10_G4b PASS: GEO-EXP10-C dominated GEO-DEAD-CONTROL on Gemma-4-E4B (SW-KV 5.897 vs 6.121; INT4+r2 4.152 vs INT3+raw 5.523).",
                "BARD blind root audit of Atlas3DSS/frm-tools (refactor/t1-true-atomics@0118b83) factored 48 Layer-0 atomics, 13 Layer-1 functionals, and exposed Russo-Zou ln(2) bits-vs-nats drift (168/168 tests PASS)."
            ],
            "01_falsified": [
                "12 empirical nogood half-spaces + unseeded prompt-only Meredith Markov on high-entropy prose (0.749x / 0.676x rollback drag)."
            ],
            "00_unknown": [
                "Native C++/CUDA fused multi-head & rollback latency.",
                "Fit-seeded Meredith throughput inside full 4+1 simplex loop.",
                "Owner merge/unblind decisions on pending PRs & blind vaults."
            ],
            "11_tensions": [
                "Compose frozen heterogeneous weights via O(M) 2-8 KB hub edges vs train clean from scratch at the A9 sparse-to-dense crossover knee."
            ]
        },
        "receipts": ["att-dae0adc1", "att-6277432f", "att-6f531e65", "att-45ad48a3", "att-1a160369", "att-12640f87", "att-3aecfa91"],
        "repos": [FRM_MAIN_REPO, UNLV_THESIS_REPO, "https://github.com/Atlas3DSS/quotient-manifold-bridges", "https://github.com/Atlas3DSS/frm-experiment-viewer"]
    },
    {
        "id": "EXP11",
        "title": "Exp 11: t=0 Quotient-Manifold Tokenizer & Hutter Prize Within 15% of Record",
        "subject": "Reversible Structural Peel + Side-Channel Quotient Tokenizer + Weyl-A2 3-Bit Neural Compressor (enwik8 / enwik9)",
        "method": "FRM",
        "ferm_subtype": "FRM-Compression-Intelligence-Substrate",
        "tracks": ["T01", "T02", "T06", "T07"],
        "status": "STAGE0_SEALED_STAGE1_RUNNING",
        "blind_lock": False,
        "what": "Rebuilds tokenization from t=0 using the verified Exp 1..10 toolkit (L0 deterministic 0-4 bit reversible structural peel, L1 side-channel case-factored Quotient Tokenizer QT-v1 with zero extra tokens, L2 standalone 39 KB C++ long-range match + bit-level context mixer, L3 Weyl-A2 3.000 bpw quantized 6M neural predictor + causal online adaptation) targeting <= +15% of the official Hutter Prize enwik9 record (fx2-cmix-T 100.42 MB -> <= 115.49 MB / <= 0.9239 bpb total S1+S2) with compounding upstream LLM B/tok and KV-cache gains.",
        "why": "Compression is intelligence: every 0.1 bpb shaved via a reversible, structurally factored quotient tokenizer compounds upward into longer LLM context, smaller KV caches, higher Meredith speculative acceptance, and smaller S2 model weights.",
        "how": "Stage 0 runs bit-exact L0 peel + L1 diagnostic + L2 39 KB C++ match/CM round-trip on full 100 MB enwik8. Stage 1 trains equal-FLOP 6M causal Transformer twins (flat-bpe vs quotient-v1) on enwik8, packs weights with Exp 10 Weyl-A2 3.000 bpw (~2.25 MB S2), and evaluates causal online adaptation + exact match mixing.",
        "where_it_fell_out": "Stage 0 COMPLETE (att-a0505a52, 979.41s): L2 standalone 39,216 B zero-neural C++ codec PASS at 1.74016 bpb total (21,752,002 B S1+S2) on full 100 MB enwik8 with 100% SHA-256 bit-exact round-trip (-0.875 bpb below prior 2.615 bpb axis1234 baseline). Honest Stage 0 catches: 27 XML tags alone peeled -6.145% (exact_sha=True), and emitting <CAP> as an extra token lifted Meredith hits +13.5% but penalized B/tok -11.1% -> replaced in Stage 1 by zero-extra-token 1-bit side-channel case bitmap with exact causal order-3 arithmetic coding.",
        "what_i_dont_know_yet": [
            "[00] Exact Stage 1 equal-FLOP held-out bpb gap between flat-bpe and side-channel quotient-v1 (QT-v1) on 6M Transformer twins (currently running on Quincy V100s).",
            "[00] Exact Weyl-A2 3.000 bpw + causal online adaptation + L2 mixer combined S1+S2 bpb on enwik8 and full 1 GB enwik9 vs the <= 0.9239 bpb (<= 115.49 MB) +15% Hutter target."
        ],
        "belnap": {
            "10_verified": [
                "Stage 0 E11_S0_G3 PASS (att-a0505a52): 39 KB standalone zero-neural C++ L0+L2 codec compressed full 100 MB enwik8 to 21,752,002 B total (1.74016 bpb, 100% SHA-256 bit-exact).",
                "L0 27-tag XML peel verified 100% bit-exact over 100,000,000 bytes (-6.145% raw, improved both L2 bpb and speed)."
            ],
            "01_falsified": [
                "Inline <CAP> prefix token design falsified for B/tok (-11.1% vs flat BPE despite +13.5% Meredith hit lift); replaced by 1-bit side-channel case bitmap."
            ],
            "00_unknown": [
                "Stage 1 equal-FLOP 6M twin bpb, Weyl-A2 3-bit neural quantization margin on 6M weights, and full enwik9 S1+S2 total vs 115.49 MB target."
            ],
            "11_tensions": [
                "Larger neural model S2 weight budget vs S1 bitstream savings under Hutter's strict S1+S2 total byte rule."
            ]
        },
        "receipts": ["att-a0505a52", "att-dae0adc1"],
        "repos": [FRM_MAIN_REPO, UNLV_THESIS_REPO, "https://github.com/Atlas3DSS/gutenbergs-manifold", "https://github.com/Atlas3DSS/monkey-fleas"]
    }
]
