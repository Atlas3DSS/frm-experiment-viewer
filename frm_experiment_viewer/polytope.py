"""Inverse-nogood static-catalog predicate filter and deterministic cut-slack ranker.

Evaluates a 5-entry hand-authored Experiment 10 candidate catalog fixture against
up to 12 empirical nogood predicate cuts (NG01-NG12). Margins are computed
deterministically from the active cuts rather than hardcoded static floats.
This module performs finite predicate filtering over a static fixture table,
not continuous Minkowski-Weyl H-to-V vertex enumeration.
"""

from __future__ import annotations

from typing import Any, Callable, Dict, List

NOGOOD_CUTS: List[Dict[str, Any]] = [
    {"id": "NG01", "name": "Global linear collar non-isometry", "source": "att-cd293667 (0/4)", "rule": "chart_mode != 'global_linear'", "desc": "Kills global Wikipedia Ridge collars (cos capped 0.22-0.38, 1.41 MB 83.3%)."},
    {"id": "NG02", "name": "Raw SVD chart tearing (N_k < 128 or no O(k))", "source": "att-9c11ce1f (Wall 2)", "rule": "N_k >= 128 and gauge == 'procrustes_Ok'", "desc": "Kills unrotated local SVD bases (28%-63% swaps) and starved charts N_k < 128."},
    {"id": "NG03", "name": "Unnormalized multi-adapter stacking (K >= 2)", "source": "att-9c11ce1f (Wall 5)", "rule": "routing == 'simplex_sum_le_1'", "desc": "Kills raw additive stacking (+12.63 to +18.41 nats at K>=2)."},
    {"id": "NG04", "name": "Naive D_j/(L-j) sliding-window KV scoring", "source": "att-5937c7d4 (SWKV 3/3)", "rule": "kv_denom in ('minW', 'exp_tau')", "desc": "Kills unclipped L-j scoring on sliding-window layers (2.79x skew)."},
    {"id": "NG05", "name": "75%-2-bit intra-layer bulk quantization cliff", "source": "att-45ad48a3 (A8 Arm B)", "rule": "min_bulk_bits >= 3", "desc": "Kills heavy 2-bit bulk allocation (lost to uniform 3-bit on both Qwen3.5-4B & Llama-3-3B)."},
    {"id": "NG06", "name": "Unilateral drafter-only Flea shift", "source": "att-d28ac80c / att-1a160369", "rule": "draft_flea != 'draft_only'", "desc": "Kills specializing 0.8B drafter without target (increases TV(p,q), drops alpha)."},
    {"id": "NG07", "name": "Unconditional speculative draft on high-H streams", "source": "att-1a160369 (A7)", "rule": "entropy_gate == True", "desc": "Requires online Shannon-entropy gate disabling speculative rollback when H > H*."},
    {"id": "NG08", "name": "TOCK-only multi-hop without early GDN state", "source": "att-0d3da734 / att-dca49af5", "rule": "beam_state == 'hybrid_q4tock_early12gdn'", "desc": "Kills TOCK-only beaming on competing rival chains (33%-46%) and naive linear GDN sums."},
    {"id": "NG09", "name": "Pure BF16 decision/boundary heads", "source": "att-e269b483 / att-45ad48a3", "rule": "boundary_dtype == 'fp32'", "desc": "Keeps thin acoustic/decision boundary heads in FP32 (0.28% FP32 == 100% FP32 abstain)."},
    {"id": "NG10", "name": "Zero-oracle in-layer Anti-Hebbian repulsion", "source": "att-f0c246d0 (0.0%)", "rule": "repair_mode != 'anti_hebbian_C'", "desc": "Kills -C in-layer repulsion (0% hard recovery, innocent recall 95%->67.5%)."},
    {"id": "NG11", "name": "English-only G1 socket calibration", "source": "att-9ebeaecb / att-5b6829a0", "rule": "socket_cal == 'balanced_multilingual_v2'", "desc": "Kills English-only socket cleaving (4x-6x non-English penalty)."},
    {"id": "NG12", "name": "Single-chart global semantic reuse & r>=8 overfit", "source": "att-6f531e65 (A1) & att-12640f87 (A5)", "rule": "multi_chart_atlas == True and adapter_rank <= 2", "desc": "Requires multi-chart local atlas (single chart drops 91%->65.3% OOD) and low-rank r<=2 (r=8 +0.1727, r=16 +0.4696)."}
]

CANDIDATE_GEOMETRIES: List[Dict[str, Any]] = [
    {
        "id": "GEO-EXP10-A (4+1 Multi-Chart O(M) Hub)",
        "fixture_kind": "static_catalog_fixture",
        "chart_mode": "local_tangent_k64_or_128", "N_k": 256, "gauge": "procrustes_Ok",
        "routing": "simplex_sum_le_1", "kv_denom": "exp_tau", "min_bulk_bits": 4,
        "draft_flea": "zero_gpu_markov_or_paired", "entropy_gate": True,
        "beam_state": "hybrid_q4tock_early12gdn", "boundary_dtype": "fp32",
        "repair_mode": "disk_vl_plus_r2_flea", "socket_cal": "balanced_multilingual_v2",
        "multi_chart_atlas": True, "adapter_rank": 2,
        "est_adapter_kb": 94.2, "est_bpw": 4.0,
        "est_derivation": "Static catalog design budget: ~86 KB r=2 INT4 adapter payload + ~8.2 KB k=128 O(k) hub; 4.0 bpw target from INT4 bulk + thin FP32 boundary heads (unbuilt Exp 10 estimate).",
        "summary": "Catalog fixture combining multi-chart k=64/128 O(M) hub + r<=2 simplex routing + tau=32 exp-decay KV + FP32 boundary heads + INT4 bulk + entropy-gated zero-GPU Markov + Disk VL + EARLY_12 GDN + V2 sockets."
    },
    {
        "id": "GEO-EXP10-B (Compact Edge: 3/4/6-bit Floor FPGA + r=2 Flea)",
        "fixture_kind": "static_catalog_fixture",
        "chart_mode": "local_tangent_k32", "N_k": 128, "gauge": "procrustes_Ok",
        "routing": "simplex_sum_le_1", "kv_denom": "minW", "min_bulk_bits": 3,
        "draft_flea": "zero_gpu_markov_or_paired", "entropy_gate": True,
        "beam_state": "hybrid_q4tock_early12gdn", "boundary_dtype": "fp32",
        "repair_mode": "disk_vl_plus_r2_flea", "socket_cal": "balanced_multilingual_v2",
        "multi_chart_atlas": True, "adapter_rank": 2,
        "est_adapter_kb": 92.6, "est_bpw": 3.5,
        "est_derivation": "Static catalog design budget: ~92 KB r=2 INT4 Flea repair + 0.562 KB k=32 O(k) hub; 3.5 bpw mixed 3/4/6-bit floor avoiding NG05 2-bit cliff (unbuilt Exp 10 estimate).",
        "summary": "Revised post-A8 FPGA catalog fixture keeping bulk floor >= 3-bit (avoiding NG05 2-bit cliff) paired with r=2 INT4 Flea repair and 0.562 KB k=32 O(k) hub."
    },
    {
        "id": "GEO-EXP10-C (Heterogeneous Cross-Attn: Sliding + DeltaNet + Dense)",
        "fixture_kind": "static_catalog_fixture",
        "chart_mode": "local_tangent_k128", "N_k": 256, "gauge": "procrustes_Ok",
        "routing": "simplex_sum_le_1", "kv_denom": "exp_tau", "min_bulk_bits": 4,
        "draft_flea": "paired_target_draft_flea", "entropy_gate": True,
        "beam_state": "hybrid_q4tock_early12gdn", "boundary_dtype": "fp32",
        "repair_mode": "disk_vl_plus_r2_flea", "socket_cal": "balanced_multilingual_v2",
        "multi_chart_atlas": True, "adapter_rank": 2,
        "est_adapter_kb": 124.2, "est_bpw": 4.0,
        "est_derivation": "Static catalog design budget: ~116 KB paired target+draft r=2 INT4 Fleas + 8.25 KB A9 k=128 hub edge; 4.0 bpw INT4 bulk target (unbuilt Exp 10 estimate).",
        "summary": "Catalog fixture using the A9-verified k=128 (8.25 KB) hub edge to compose 5:1 sliding-window Gemma-4 + GatedDeltaNet Qwen3.5 + Dense GQA Llama-3/Qwen2.5 with paired target+draft Fleas."
    },
    {
        "id": "GEO-EXP10-D (Weyl Hexagonal / D4-E8 Lattice Tube Quantizer)",
        "fixture_kind": "static_catalog_fixture",
        "chart_mode": "local_tangent_k64", "N_k": 256, "gauge": "procrustes_Ok",
        "routing": "simplex_sum_le_1", "kv_denom": "exp_tau", "min_bulk_bits": 3,
        "draft_flea": "zero_gpu_markov_or_paired", "entropy_gate": True,
        "beam_state": "hybrid_q4tock_early12gdn", "boundary_dtype": "fp32",
        "repair_mode": "disk_vl_plus_r2_flea", "socket_cal": "balanced_multilingual_v2",
        "multi_chart_atlas": True, "adapter_rank": 1,
        "est_adapter_kb": 68.1, "est_bpw": 3.2,
        "est_derivation": "Static catalog design budget: r=1 simplex adapter (~64 KB) + k=64 hub (~4.1 KB); 3.2 bpw exploratory lattice target above 3-bit floor (unbuilt Exp 10 estimate).",
        "summary": "Exploratory boundary catalog fixture testing D4 24-Cell / E8 / hexagonal cross-sections with r=1 simplex adapters below 3.5 bpw."
    },
    {
        "id": "GEO-DEAD-CONTROL (Violates All 12 Empirical Nogoods)",
        "fixture_kind": "static_catalog_fixture",
        "chart_mode": "global_linear", "N_k": 64, "gauge": "raw_svd",
        "routing": "raw_sum", "kv_denom": "naive_L_minus_j", "min_bulk_bits": 2,
        "draft_flea": "draft_only", "entropy_gate": False,
        "beam_state": "tock_only", "boundary_dtype": "bf16",
        "repair_mode": "anti_hebbian_C", "socket_cal": "english_only",
        "multi_chart_atlas": False, "adapter_rank": 8,
        "est_adapter_kb": 1440.0, "est_bpw": 3.0,
        "est_derivation": "Empirical negative control fixture referencing att-cd293667 1.41 MB (~1440 KB) global Ridge collar and 2-bit bulk violation.",
        "summary": "Canary negative control violating all 12 nogoods simultaneously; must always be pruned by predicate filtering."
    }
]


_CUT_PREDICATES: Dict[str, Callable[[Dict[str, Any]], bool]] = {
    "NG01": lambda g: g["chart_mode"] != "global_linear",
    "NG02": lambda g: g["N_k"] >= 128 and g["gauge"] == "procrustes_Ok",
    "NG03": lambda g: g["routing"] == "simplex_sum_le_1",
    "NG04": lambda g: g["kv_denom"] in ("minW", "exp_tau"),
    "NG05": lambda g: g["min_bulk_bits"] >= 3,
    "NG06": lambda g: g["draft_flea"] != "draft_only",
    "NG07": lambda g: g["entropy_gate"] == True,
    "NG08": lambda g: g["beam_state"] == "hybrid_q4tock_early12gdn",
    "NG09": lambda g: g["boundary_dtype"] == "fp32",
    "NG10": lambda g: g["repair_mode"] != "anti_hebbian_C",
    "NG11": lambda g: g["socket_cal"] == "balanced_multilingual_v2",
    "NG12": lambda g: g["multi_chart_atlas"] == True and g["adapter_rank"] <= 2,
}


def compute_cut_slack(geo: Dict[str, Any], cut_id: str) -> float:
    """Return deterministic normalized signed slack of a candidate against one nogood cut.

    Positive slack indicates strict interior clearance; 0.0 indicates boundary contact;
    negative slack indicates cut violation. Numeric constraints (NG02, NG05, NG12)
    compute normalized distance to their empirical thresholds; discrete predicates
    contribute +1.0 when satisfied and -1.0 when violated.
    """
    if cut_id == "NG02":
        num_slack = (float(geo["N_k"]) - 128.0) / 128.0
        if geo["gauge"] != "procrustes_Ok":
            return min(-1.0, num_slack)
        return num_slack
    if cut_id == "NG05":
        return float(geo["min_bulk_bits"]) - 3.0
    if cut_id == "NG12":
        rank_slack = (2.0 - float(geo["adapter_rank"])) / 2.0
        if not bool(geo["multi_chart_atlas"]):
            return min(-1.0, rank_slack)
        return rank_slack
    pred = _CUT_PREDICATES.get(cut_id)
    if pred is None:
        raise KeyError(f"Unknown nogood cut id: {cut_id}")
    return 1.0 if pred(geo) else -1.0


def eval_polytope(active_cut_ids: List[str]) -> List[Dict[str, Any]]:
    """Filter static candidate catalog against active nogood cuts and rank by computed cut slack."""
    active_set = set(active_cut_ids)
    active = [ng["id"] for ng in NOGOOD_CUTS if ng["id"] in active_set]
    out: List[Dict[str, Any]] = []
    for geo in CANDIDATE_GEOMETRIES:
        violated: List[str] = []
        slacks: Dict[str, float] = {}
        for cid in active:
            ok = _CUT_PREDICATES[cid](geo)
            if not ok:
                violated.append(cid)
            slacks[cid] = round(compute_cut_slack(geo, cid), 4)
        min_slack = round(min(slacks.values()), 4) if slacks else 0.0
        mean_slack = round(sum(slacks.values()) / len(slacks), 4) if slacks else 0.0
        out.append(
            {
                **geo,
                "certifies_zero_unknowns": False,
                "feasible": len(violated) == 0,
                "violated_cuts": violated,
                "min_cut_slack": min_slack,
                "mean_cut_slack": mean_slack,
                "cut_slacks": slacks,
            }
        )
    out.sort(
        key=lambda r: (
            not r["feasible"],
            -r["min_cut_slack"],
            -r["mean_cut_slack"],
            r["est_adapter_kb"],
        )
    )
    return out
