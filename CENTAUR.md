# CENTAUR Protocol: UNLV Thesis Track Taxonomy & FRM/FERM Spin-Out Graph

This document is the mid-layer reviewer map for [README.md](README.md). Every experiment and spin-out repository listed here ties directly back to the FRM main repository ([Atlas3DSS/frm-tools](https://github.com/Atlas3DSS/frm-tools)) and [Atlas3DSS/unlv-masters-thesis](https://github.com/Atlas3DSS/unlv-masters-thesis).

## 1. UNLV Thesis Tracks (`01`-`07`) & FERM/FRM Subtypes

| Track | Method | FERM/FRM Subtype | Experiments | Atomic Repositories |
|---|---|---|---|---|
| **01 Anthropology & Linguistics** | FERM | Reflexive Ethnography, Folklore Atomics & Phonology | Exp 7, Exp 8, Exp 10 | [gutenbergs-slide-deck](https://github.com/Atlas3DSS/gutenbergs-slide-deck), [platos-toolkit](https://github.com/Atlas3DSS/platos-toolkit) |
| **02 Machine Learning & Systems** | FRM | Deterministic Kernels, Sockets, State Beaming, KV Measure & Speculation | Exp 1-3, Exp 6, Exp 8-10 | [meredith-entropy-spec-draft](https://github.com/Atlas3DSS/meredith-entropy-spec-draft), [sliding-window-kv-radon-nikodym](https://github.com/Atlas3DSS/sliding-window-kv-radon-nikodym), [gutenbergs-manifold](https://github.com/Atlas3DSS/gutenbergs-manifold), [monkey-fleas](https://github.com/Atlas3DSS/monkey-fleas) |
| **03 International Relations** | FERM | Brine-Map Equilibria & Treaty-Summary Limits | Exp 7 | [unlv-masters-thesis](https://github.com/Atlas3DSS/unlv-masters-thesis) (`03_international_relations/`) |
| **04 Political Science & Policy** | FERM | Statutory Reconciliation & Airlock Verification | Exp 4, Exp 7 | [frm-tools](https://github.com/Atlas3DSS/frm-tools) |
| **05 Business & Microeconomics** | FERM | Local-Context Capital, Dual-Tunnel Risk & Enclosure Audits | Exp 5, Exp 7 | [enclosure-bullshit-tunnel](https://github.com/Atlas3DSS/enclosure-bullshit-tunnel) |
| **06 Falsification & Prior Updates** | FRM | Hostile Kills, Confound Pruning & Nogood Hypergraph Percolation | Exp 1-10 | [frm-tools](https://github.com/Atlas3DSS/frm-tools), [atlas-nogood-hypergraph](https://github.com/Atlas3DSS/atlas-nogood-hypergraph), [ferm-falsified-bundles](https://github.com/Atlas3DSS/ferm-falsified-bundles) |
| **07 Mathematics (Minor Sub-Thesis)** | FRM | Quotient-Manifold Conservation, Holonomy & Polytope Duality | Exp 3, Exp 6-10 | [quotient-manifold-bridges](https://github.com/Atlas3DSS/quotient-manifold-bridges), [local-tangent-procrustes-hub](https://github.com/Atlas3DSS/local-tangent-procrustes-hub) |

## 2. Human-in-the-Loop Navigation Workflow

1. Open `http://127.0.0.1:8795/` (or run `python3 -B -m frm_experiment_viewer.cli unknowns`).
2. Filter by UNLV Track (`T01`-`T07`) or FERM/FRM Method (`FRM` vs `FERM`).
3. Read each experiment's highlighted **`[00]` What I Don't Know Yet** panel before proposing any new Experiment 10 arm.
4. Use the **Inverse-Nogood Plausible-Geometry Synthesizer** tab to toggle any subset of the `12` empirical nogood cuts (`NG01`-`NG12`) and verify which Experiment 10 geometries survive inside the complement polytope and with what Chebyshev margin.

## 3. Data Provenance & Opt-In Hooks

- All summaries in [frm_experiment_viewer/registry.py](frm_experiment_viewer/registry.py) cite verified public attestation receipts (`att-*`) and immutable public repositories only.
- Standalone offline operation requires zero external services; optional ecosystem links resolve to public `Atlas3DSS/*` repositories.
- `certifies_zero_unknowns: false`.
