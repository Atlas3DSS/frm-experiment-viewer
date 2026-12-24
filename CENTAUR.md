# CENTAUR Protocol: UNLV Thesis Track Taxonomy & FRM/FERM Spin-Out Graph

This document is the mid-layer reviewer map for [README.md](README.md). Every experiment and spin-out repository listed here ties directly back to the FRM main repository ([Atlas3DSS/frm-tools](https://github.com/Atlas3DSS/frm-tools)) and [Atlas3DSS/unlv-masters-thesis](https://github.com/Atlas3DSS/unlv-masters-thesis).

## 1. UNLV Thesis Tracks (`01`-`07`) & FERM/FRM Subtypes

| Track | Method | FERM/FRM Subtype | Experiments | Atomic Repositories |
|---|---|---|---|---|
| **01 Anthropology (Geertzian Wrapper -> 01A Linguistics, 01B The Arts, 01C Embodied Kinesthetics)** | FERM | Outer Geertzian/FERM wrapper around 01A Linguistics/Clicks (`Gutenberg`), 01B The Arts (`Plato`), and 01C Sign Language (Auslan SLP), Dance, Ballet, Gymnastics & Micro-Movements | Exp 7, Exp 8, Exp 10 | [gutenbergs-slide-deck](https://github.com/Atlas3DSS/gutenbergs-slide-deck), [platos-toolkit](https://github.com/Atlas3DSS/platos-toolkit), [platos-kaleidoscope](https://github.com/Atlas3DSS/platos-kaleidoscope), [era-01-cuneiform-bronze](https://github.com/Atlas3DSS/era-01-cuneiform-bronze), [era-02-axial-classical](https://github.com/Atlas3DSS/era-02-axial-classical), [era-03-manuscript-codex](https://github.com/Atlas3DSS/era-03-manuscript-codex) |
| **02 Machine Learning & Systems** | FRM | Deterministic Kernels, Sockets, State Beaming, KV Measure & Speculation | Exp 1-3, Exp 6, Exp 8-10 | [meredith-entropy-spec-draft](https://github.com/Atlas3DSS/meredith-entropy-spec-draft), [sliding-window-kv-radon-nikodym](https://github.com/Atlas3DSS/sliding-window-kv-radon-nikodym), [atlas-sacred-wuu-kv-falsifier](https://github.com/Atlas3DSS/atlas-sacred-wuu-kv-falsifier), [gutenbergs-manifold](https://github.com/Atlas3DSS/gutenbergs-manifold), [monkey-fleas](https://github.com/Atlas3DSS/monkey-fleas) |
| **03 International Relations** | FERM | Brine-Map Equilibria, IR Kaleidoscope & Transnational-Bloc Canary (IMF/ASEAN/Arab League/OPEC/SCO/GCC) | Exp 7 | [unlv-masters-thesis](https://github.com/Atlas3DSS/unlv-masters-thesis) (`03_international_relations/`) |
| **04 Political Science & Policy** | FERM | Statutory Reconciliation, Civic Kaleidoscope & Zero-LLM Constituent Verification | Exp 4, Exp 7 | [frm-tools](https://github.com/Atlas3DSS/frm-tools) |
| **05 Business & Microeconomics** | FERM | Local-Context Capital, 4-8 Bit Variance Pump, Microfinance & NDA-Locked Commercial IP Boundary | Exp 5, Exp 7 | [enclosure-bullshit-tunnel](https://github.com/Atlas3DSS/enclosure-bullshit-tunnel) |
| **06 Falsification & Prior Updates** | FRM | Hostile Kills, Confound Pruning & Nogood Hypergraph Percolation | Exp 1-10 | [frm-tools](https://github.com/Atlas3DSS/frm-tools), [frm-experiment-viewer](https://github.com/Atlas3DSS/frm-experiment-viewer), [atlas-nogood-hypergraph](https://github.com/Atlas3DSS/atlas-nogood-hypergraph), [ferm-falsified-bundles](https://github.com/Atlas3DSS/ferm-falsified-bundles) |
| **07 Mathematics (Minor Sub-Thesis)** | FRM | Quotient-Manifold Conservation, Holonomy & Polytope Duality | Exp 3, Exp 6-10 | [quotient-manifold-bridges](https://github.com/Atlas3DSS/quotient-manifold-bridges), [local-tangent-procrustes-hub](https://github.com/Atlas3DSS/local-tangent-procrustes-hub), [era-04-gutenberg-print-horizon](https://github.com/Atlas3DSS/era-04-gutenberg-print-horizon) |

## 2. Human-in-the-Loop Navigation Workflow

1. Open `http://127.0.0.1:8795/` (or run `python3 -B -m frm_experiment_viewer.cli unknowns`).
2. Filter by UNLV Track (`T01`-`T07`) or FERM/FRM Method (`FRM` vs `FERM`).
3. Read each experiment's highlighted **`[00]` What I Don't Know Yet** panel before proposing any new Experiment 10 arm.
4. Use the **Inverse-Nogood Predicate Filter** tab to toggle any subset of the `12` empirical nogood cuts (`NG01`-`NG12`) and verify which of the `5` static Experiment 10 candidate catalog fixtures survive and their computed cut slack (`min_cut_slack`, `mean_cut_slack`).

## 3. Data Provenance & Opt-In Hooks

- All summaries in [frm_experiment_viewer/registry.py](frm_experiment_viewer/registry.py) (`19` live spin-out repositories, `10` experiments, `12` empirical nogood cuts) cite verified public attestation receipts (`att-*`) and immutable public repositories only.
- Standalone offline operation requires zero external services and imposes no forced workflow; users integrating verified experiment navigation with local inference or ledger stacks can optionally inspect [Atlas3DSS/atlas-ingine](https://github.com/Atlas3DSS/atlas-ingine), [Atlas3DSS/atlas-verified-ledger](https://github.com/Atlas3DSS/atlas-verified-ledger), [Atlas3DSS/atlas-decision-966](https://github.com/Atlas3DSS/atlas-decision-966), and [Atlas3DSS/atlas-omni-wallet](https://github.com/Atlas3DSS/atlas-omni-wallet).
- `certifies_zero_unknowns: false`.
