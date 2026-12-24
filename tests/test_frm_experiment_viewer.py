"""Deterministic offline tests for FRM/FERM Experiment 1-10 Thesis Navigator."""

from __future__ import annotations

import ast
import contextlib
import io
import json
import pathlib
import re
import unittest

from frm_experiment_viewer import (
    EXPERIMENTS,
    FRM_MAIN_REPO,
    NOGOOD_CUTS,
    SPINOUT_REPOS,
    THESIS_TRACKS,
    eval_polytope,
)
from frm_experiment_viewer.cli import main as cli_main
from frm_experiment_viewer.server import build_bootstrap_payload

ROOT = pathlib.Path(__file__).resolve().parent.parent


class TestFrmExperimentViewer(unittest.TestCase):
    """Verify Experiment 1-10 schema, 0-bit blinding, polytope synthesis, and hygiene."""

    def test_experiments_and_tracks_coverage(self) -> None:
        """Confirm all 11 experiments map cleanly to tracks, subjects, and subtypes."""
        self.assertEqual(len(EXPERIMENTS), 11)
        self.assertEqual(len(THESIS_TRACKS), 7)
        track_ids = {t["id"] for t in THESIS_TRACKS}
        seen_ids = []
        for exp in EXPERIMENTS:
            seen_ids.append(exp["id"])
            self.assertIn(exp["method"], {"FRM", "FERM"})
            self.assertTrue(exp["subject"])
            self.assertTrue(exp["ferm_subtype"])
            self.assertTrue(exp["what_i_dont_know_yet"])
            self.assertIn(FRM_MAIN_REPO, exp["repos"])
            for tid in exp["tracks"]:
                self.assertIn(tid, track_ids)
        self.assertEqual(seen_ids, [f"EXP{i}" for i in range(1, 12)])

    def test_inverse_nogood_polytope_prunes_dead_control(self) -> None:
        """Confirm all 12 nogood cuts prune the negative control and keep Exp 10 survivors."""
        all_cuts = [c["id"] for c in NOGOOD_CUTS]
        self.assertEqual(len(all_cuts), 12)
        res = eval_polytope(all_cuts)
        feasible = [r for r in res if r["feasible"]]
        killed = [r for r in res if not r["feasible"]]
        self.assertEqual(len(feasible), 4)
        self.assertEqual(len(killed), 1)
        self.assertEqual(len(killed[0]["violated_cuts"]), 12)
        # Deterministic computed cut-slack ordering (no hardcoded static chebyshev_margin)
        self.assertNotIn("chebyshev_margin", feasible[0])
        self.assertEqual(feasible[0]["fixture_kind"], "static_catalog_fixture")
        self.assertFalse(feasible[0]["certifies_zero_unknowns"])
        self.assertGreaterEqual(feasible[0]["mean_cut_slack"], feasible[1]["mean_cut_slack"])
        self.assertLess(killed[0]["min_cut_slack"], 0.0)
        # Subset sensitivity: changing active cuts changes computed cut_slacks deterministically
        sub_res = eval_polytope(["NG05"])
        self.assertEqual(len(sub_res[0]["cut_slacks"]), 1)
        self.assertIn("NG05", sub_res[0]["cut_slacks"])

    def test_bootstrap_and_cli(self) -> None:
        """Verify bootstrap payload, spin-out registry, and offline CLI commands."""
        boot = build_bootstrap_payload()
        self.assertFalse(boot["certifies_zero_unknowns"])
        self.assertGreaterEqual(len(SPINOUT_REPOS), 10)
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            self.assertEqual(cli_main(["list-tracks"]), 0)
            self.assertEqual(cli_main(["unknowns", "--exp", "EXP10"]), 0)
            self.assertEqual(cli_main(["synthesize"]), 0)
            self.assertEqual(cli_main(["spinouts"]), 0)
        self.assertIn("EXP10", buf.getvalue())

    def test_strict_hygiene_zero_blind_leaks_and_pep257(self) -> None:
        """Verify zero local paths, zero internal slugs, zero dashes, and PEP 257."""
        banned_path = "/home/" + "orwel"
        banned_mnt = "/mnt/" + "nvme"
        banned_re = re.compile(
            "Freak" + "azoid|\\bVi" + "k\\b|\\bMu" + "rp\\b|\\bthomas\\b|\\bqax\\b",
            re.I,
        )
        for p in sorted(ROOT.rglob("*")):
            if not p.is_file() or ".git" in p.parts or "__pycache__" in p.parts or p.name == "LICENSE":
                continue
            if p.suffix in {".py", ".md", ".toml", ".txt"}:
                txt = p.read_text(encoding="utf-8")
                self.assertNotIn(banned_path, txt, msg=str(p))
                self.assertNotIn(banned_mnt, txt, msg=str(p))
                self.assertIsNone(banned_re.search(txt), msg=str(p))
                body = txt.split("<!-- /ATLAS-AXIOM0-NO-CLAUDE-BLOCK -->", 1)[-1]
                if p.suffix == ".md":
                    self.assertNotIn("\u2014", body, msg=str(p))
                    self.assertNotIn("\u2013", body, msg=str(p))
            if p.suffix == ".py":
                tree = ast.parse(p.read_text(encoding="utf-8"), filename=str(p))
                self.assertIsNotNone(ast.get_docstring(tree), msg=str(p))
                for node in ast.walk(tree):
                    if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                        if not node.name.startswith("_"):
                            self.assertIsNotNone(ast.get_docstring(node), msg=f"{p}:{node.lineno}:{node.name}")


if __name__ == "__main__":
    unittest.main()
