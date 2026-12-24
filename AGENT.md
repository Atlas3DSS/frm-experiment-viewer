# AGENT Contract: CLI, HTTP API, & Blinding Invariants

This document defines the machine-facing interface for `frm-experiment-viewer`.

## 1. CLI Subcommands

Entry point: `python3 -B -m frm_experiment_viewer.cli <subcommand>` (or installed `frm-experiment-viewer`).

| Subcommand | Output | Exit Code |
|---|---|---|
| `list-tracks` | Lists Tracks `T01`-`T07` with FERM/FRM method and subtype | `0` |
| `unknowns [--exp EXP1..EXP10]` | Prints every `[00]` open unknown for one or all experiments | `0` |
| `synthesize` | Runs the 12-cut nogood predicate filter over the 5-entry static candidate catalog and outputs JSON cut-slack rankings | `0` |
| `spinouts` | Lists all linked FRM/FERM spin-out repositories tied to `Atlas3DSS/frm-tools` | `0` |
| `serve [--port 8795]` | Starts strictly local (`127.0.0.1`) HTTP UI & JSON server | `0` |

## 2. Localhost HTTP API (`127.0.0.1` ONLY)

- `GET /`: Single-page HTML thesis navigator UI (zero external CDN requests).
- `GET /api/bootstrap`: Returns JSON `{certifies_zero_unknowns: false, frm_main_repo, unlv_thesis_repo, tracks, spinouts, experiments, nogood_cuts, default_polytope}`.
- `GET /api/synthesize?cuts=NG01,NG02,...`: Evaluates the specified active nogood cut subset over the 5-entry static candidate catalog fixture and returns sorted candidate records with `feasible`, `violated_cuts`, `min_cut_slack`, `mean_cut_slack`, `cut_slacks`, and `certifies_zero_unknowns: false`.

## 3. Hard Safety & 0-Bit Blinding Invariants

- Bind address is hard-coded to `127.0.0.1` (`server.py`); never binds `0.0.0.0`.
- Zero reads from blind vaults or local private directories; zero hardcoded filesystem paths.
- Verification suite (`14` hashed files / `15` tracked total, `4` unit tests, `19` spin-out repositories, license `LicenseRef-Apache-2.0-WITH-MITNC-1.0` in [LICENSE](LICENSE)):

```bash
sha256sum --strict -c SHA256SUMS.txt
python3 -B -W error -m unittest discover -s tests -p 'test_*.py' -v
```
- `certifies_zero_unknowns: false`.
