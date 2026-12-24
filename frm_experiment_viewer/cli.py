"""Offline CLI for FRM/FERM Experiment 1-10 Thesis Navigator & Synthesizer."""

from __future__ import annotations

import argparse
import json
from typing import List, Optional

from .polytope import NOGOOD_CUTS, eval_polytope
from .registry import EXPERIMENTS, FRM_MAIN_REPO, SPINOUT_REPOS, THESIS_TRACKS
from .server import serve_localhost


def main(argv: Optional[List[str]] = None) -> int:
    """Run offline inspection subcommands or start the 127.0.0.1 localhost UI."""
    parser = argparse.ArgumentParser(
        prog="frm-experiment-viewer",
        description="Localhost FRM/FERM Experiment 1-10 Thesis Navigator.",
    )
    sub = parser.add_subparsers(dest="cmd", required=True)
    p_serve = sub.add_parser("serve", help="Start strictly 127.0.0.1 HTTP viewer")
    p_serve.add_argument("--port", type=int, default=8795)
    sub.add_parser("list-tracks", help="List all 7 UNLV thesis tracks and FERM/FRM subtypes")
    p_unk = sub.add_parser("unknowns", help="List open [00] unknowns per experiment")
    p_unk.add_argument("--exp", default="ALL")
    sub.add_parser("synthesize", help="Run inverse-nogood predicate filter and cut-slack ranker across all 12 cuts")
    sub.add_parser("spinouts", help="List spin-out repository graph tied to Atlas3DSS/frm-tools")
    args = parser.parse_args(argv)

    if args.cmd == "serve":
        serve_localhost(args.port)
        return 0
    if args.cmd == "list-tracks":
        print(json.dumps({"frm_main_repo": FRM_MAIN_REPO, "tracks": THESIS_TRACKS}, indent=2))
        return 0
    if args.cmd == "unknowns":
        items = [e for e in EXPERIMENTS if args.exp == "ALL" or e["id"] == args.exp]
        out = [{"id": e["id"], "subtype": e["ferm_subtype"], "unknowns": e["what_i_dont_know_yet"]} for e in items]
        print(json.dumps({"certifies_zero_unknowns": False, "experiments": out}, indent=2))
        return 0
    if args.cmd == "synthesize":
        all_cuts = [c["id"] for c in NOGOOD_CUTS]
        print(json.dumps({"active_cuts": all_cuts, "geometries": eval_polytope(all_cuts)}, indent=2))
        return 0
    if args.cmd == "spinouts":
        print(json.dumps({"frm_main_repo": FRM_MAIN_REPO, "spinouts": SPINOUT_REPOS}, indent=2))
        return 0
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
