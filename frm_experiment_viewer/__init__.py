"""Zero-dependency FRM/FERM Experiment 1-10 Thesis Viewer & Polytope Synthesizer."""

from .polytope import CANDIDATE_GEOMETRIES, NOGOOD_CUTS, eval_polytope
from .registry import EXPERIMENTS, FRM_MAIN_REPO, SPINOUT_REPOS, THESIS_TRACKS

__all__ = [
    "CANDIDATE_GEOMETRIES",
    "EXPERIMENTS",
    "FRM_MAIN_REPO",
    "NOGOOD_CUTS",
    "SPINOUT_REPOS",
    "THESIS_TRACKS",
    "eval_polytope",
]
