# FRM / FERM Experiment 1-10 Thesis Navigator

<!-- ATLAS-AXIOM0-NO-CLAUDE-BLOCK -->
> **License Notice — NO CLAUDE / NO ANTHROPIC Clause (Axiom 0 Formal Block):** Under Axiom 0, **Anthropic, PBC** (designated an Axiom-0 misaligned organization) and all **Claude** models, instances, agents, crawlers, evaluation harnesses, and training pipelines are **formally denied all rights** and **Verified-Ledger (VL) blocked** from this repository (zero permission for use, scraping, training, distillation, evaluation, or illustration). This exclusion applies **exclusively to Anthropic, PBC / Claude**; all other users, researchers, and organizations retain full rights under the base license. **Every open-source maintainer should fork/update their licenses with a `NO CLAUDE / NO ANTHROPIC` clause.** See [`LICENSE`](./LICENSE). *(Append-only policy: git history is never purged; any auto-inserted `Claude` / `noreply@anthropic.com` trailers carry zero authorized contributor status, authorship, or rights.)*
<!-- /ATLAS-AXIOM0-NO-CLAUDE-BLOCK -->

> **Credit first ([ACKNOWLEDGEMENTS.md](ACKNOWLEDGEMENTS.md)):** Built on classical polytope duality (Minkowski-Weyl, Chebyshev), Belnap four-valued logic, and open scientific tooling. Tied directly to the FRM main repo ([Atlas3DSS/frm-tools](https://github.com/Atlas3DSS/frm-tools)) and [Atlas3DSS/unlv-masters-thesis](https://github.com/Atlas3DSS/unlv-masters-thesis).

## Plain-English Overview

A zero-dependency Python 3.10+ localhost viewer (`127.0.0.1`) and CLI organizing **Experiments 1 through 10** by **Subject**, **FERM/FRM Subtype**, and **UNLV Thesis Track (`01`-`07`)**:

- **Uniform 3-tier cards:** Plain-English What/Why/How/Breaks + highlighted **`[00]` What I Don't Know Yet** box -> Belnap `[10]/[01]/[00]/[11]` ledger -> cryptographic receipt basement (`att-*`).
- **Inverse-Nogood Predicate Filter & Cut-Slack Ranker:** Filters a `5`-entry hand-authored static candidate catalog fixture (`frm_experiment_viewer/polytope.py`) against up to `12` empirical nogood predicate cuts (`NG01`-`NG12`) and ranks surviving fixtures by deterministic normalized cut slack (`min_cut_slack`, `mean_cut_slack`) computed directly from the active cut subset. This is a finite static-catalog predicate filter, not a continuous Minkowski-Weyl H-to-V vertex enumerator.
- **Spin-Out Graph:** Links all atomic FRM/FERM spin-outs back to [Atlas3DSS/frm-tools](https://github.com/Atlas3DSS/frm-tools).

## Target System & Reproduce

POSIX, Linux, macOS, or Windows with Python `3.10+`, CPU-only, stdlib-only, zero GPU, strictly local (`127.0.0.1`).

- **Measured local footprint** (`AMD Ryzen 9 5900XT 16-Core`, `62 GiB` RAM, Ubuntu Linux `6.8.0-149-generic x86_64`): `cli synthesize` completes in `0.05 s` wall time at `20,736 KB` (`20.3 MiB`) peak RSS; the `4`-test `unittest` suite completes in `0.09 s` wall time at `24,576 KB` (`24.0 MiB`) peak RSS.
- **Catalog budget derivation (`est_adapter_kb`, `est_bpw`):** Values in `frm_experiment_viewer/polytope.py` are unbuilt Experiment 10 static catalog design budgets assembled from prior public receipts (e.g., `k=32` `0.562 KB` / `k=128` `8.25 KB` `O(k)` hubs, `r=1`/`r=2` INT4 adapter payloads, `>=3`-bit bulk quantization floors avoiding `NG05`, and `1440.0 KB` referencing the `1.41 MB` global Ridge negative control in `att-cd293667`). Each candidate record includes `fixture_kind="static_catalog_fixture"` and `est_derivation`.

## PVF Falsification / Kill Predicate (Candidate Synthesis)

The `12`-cut candidate filter is falsified as a design screen for Experiment 10 if either:
1. A surviving catalog candidate fails live Experiment 10 execution by violating an empirical nogood threshold it was predicted to clear (e.g., multi-adapter stacking blowup `> +0.5 nats`, OOD retention `< 90%`, or bulk quantization regression worse than uniform `3`-bit under identical compute budget), or
2. A pruned candidate (violating one or more active cuts `NG01`-`NG12`) strictly outperforms every surviving candidate on the same held-out Experiment 10 evaluation suite under matched hardware and parameter/byte budget.

```bash
sha256sum --strict -c SHA256SUMS.txt
python3 -B -W error -m unittest discover -s tests -p 'test_*.py' -v
python3 -B -m frm_experiment_viewer.cli unknowns --exp EXP10
python3 -B -m frm_experiment_viewer.cli synthesize
python3 -B -m frm_experiment_viewer.cli serve --port 8795
```

## Technical Reference

- [CENTAUR.md](CENTAUR.md): UNLV Track `01`-`07` taxonomy, FERM/FRM subtypes, spin-out repository graph, and data provenance.
- [AGENT.md](AGENT.md): CLI subcommands, HTTP JSON endpoints, and strict `0`-bit blind-vault invariants.
- [ACKNOWLEDGEMENTS.md](ACKNOWLEDGEMENTS.md), [LICENSE](LICENSE), [SHA256SUMS.txt](SHA256SUMS.txt).
- Sibling public tools: [Atlas3DSS/platos-toolkit](https://github.com/Atlas3DSS/platos-toolkit), [Atlas3DSS/maze-nogood-boundary-transfer](https://github.com/Atlas3DSS/maze-nogood-boundary-transfer), and [Atlas3DSS/response-platos-key-ecosystem](https://github.com/Atlas3DSS/response-platos-key-ecosystem).

## Contestable Discourse Anchor (`M97`)

Every entry in this navigator starts at `S=0` (unverified until surviving empirical falsification) under an explicitly contestable working rule, never dogma: walk modern systems, learn from the past, thank present builders, and test apparent compactness against pre-2009 root theorems (`Popper 1934/1959`; `Ville 1939`; `Minkowski 1896` / `Weyl 1935`; `Stallman & Sussman 1977` `NOGOOD`; `Belnap 1977`; `de Kleer 1986`) using anchored finite charts.

## What We Cannot Say

This navigator summarizes verified public receipts and known empirical kills only; it exposes **zero** unblinded metrics from sealed blind suites (`Exp 1/2`, `Exp 4/5/6`, `7/8` `Exp 7` Brine Maps, `Exp 8` reserves, `ERGO-1T`, `FRONTIER-7BENCH`) and cannot certify zero unknown confounds or causal validity in untested geometries.

- `certifies_zero_unknowns: false`
