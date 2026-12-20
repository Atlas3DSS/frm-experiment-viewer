"""Localhost-only (127.0.0.1) HTTP viewer for FRM/FERM Experiments 1-10."""

from __future__ import annotations

import http.server
import json
import socketserver
import urllib.parse
from typing import Any, Dict

from .polytope import NOGOOD_CUTS, eval_polytope
from .registry import EXPERIMENTS, FRM_MAIN_REPO, SPINOUT_REPOS, THESIS_TRACKS, UNLV_THESIS_REPO

HTML_PAGE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width,initial-scale=1" />
<title>FRM / FERM Experiment 1-10 Thesis Navigator</title>
<style>
  :root { --bg:#0d1117; --card:#161b22; --border:#30363d; --text:#e6edf3; --muted:#8b949e;
    --green:#3fb950; --red:#f85149; --amber:#d29922; --purple:#a371f7; --blue:#58a6ff; }
  * { box-sizing:border-box; }
  body { margin:0; font-family:ui-sans-serif,system-ui,-apple-system,Segoe UI,sans-serif; background:var(--bg); color:var(--text); line-height:1.45; }
  header { padding:14px 22px; border-bottom:1px solid var(--border); display:flex; flex-wrap:wrap; justify-content:space-between; align-items:center; gap:10px; background:#0b0f14; }
  h1 { margin:0; font-size:1.12rem; }
  .badge { display:inline-block; padding:2px 8px; border-radius:999px; font-size:0.74rem; font-weight:600; border:1px solid var(--border); margin-right:4px; }
  .b-green { color:var(--green); border-color:var(--green); }
  .b-red { color:var(--red); border-color:var(--red); }
  .b-amber { color:var(--amber); border-color:var(--amber); }
  .b-blue { color:var(--blue); border-color:var(--blue); }
  .b-purple { color:var(--purple); border-color:var(--purple); }
  nav { display:flex; gap:8px; padding:10px 22px; border-bottom:1px solid var(--border); background:#11161d; flex-wrap:wrap; align-items:center; }
  nav button { background:var(--card); color:var(--text); border:1px solid var(--border); padding:6px 13px; border-radius:6px; cursor:pointer; font-weight:600; }
  nav button.active { background:var(--blue); color:#0d1117; border-color:var(--blue); }
  select { background:var(--card); color:var(--text); border:1px solid var(--border); padding:6px 10px; border-radius:6px; }
  main { max-width:1300px; margin:0 auto; padding:18px 22px; }
  .layout { display:grid; grid-template-columns:300px 1fr; gap:16px; }
  @media (max-width:900px){ .layout { grid-template-columns:1fr; } }
  .sidebar { display:flex; flex-direction:column; gap:7px; }
  .exp-btn { text-align:left; background:var(--card); color:var(--text); border:1px solid var(--border); padding:9px 11px; border-radius:8px; cursor:pointer; }
  .exp-btn.active { border-color:var(--blue); background:#1b2430; }
  .sub { display:block; font-size:0.75rem; color:var(--muted); margin-top:3px; }
  .card { background:var(--card); border:1px solid var(--border); border-radius:10px; padding:15px 17px; margin-bottom:13px; }
  .unknown-box { background:#211a0b; border:1px solid var(--amber); border-radius:8px; padding:11px 14px; margin:12px 0; }
  .unknown-box h3 { margin:0 0 6px; color:var(--amber); font-size:0.93rem; }
  .grid2 { display:grid; grid-template-columns:1fr 1fr; gap:12px; }
  @media (max-width:800px){ .grid2 { grid-template-columns:1fr; } }
  .belnap { border-radius:8px; padding:11px; border:1px solid var(--border); background:#0f141b; }
  .belnap h4 { margin:0 0 6px; font-size:0.85rem; }
  ul { margin:4px 0 0 18px; padding:0; }
  li { margin-bottom:4px; font-size:0.89rem; }
  .muted { color:var(--muted); font-size:0.85rem; }
  code { background:#0b0f14; padding:1px 5px; border-radius:4px; font-size:0.83rem; }
  details { border:1px solid var(--border); border-radius:8px; padding:9px 13px; margin-top:10px; background:#0f141b; }
  summary { cursor:pointer; font-weight:600; }
  .cut-row { display:flex; align-items:flex-start; gap:8px; padding:6px 0; border-bottom:1px solid #21262d; font-size:0.87rem; }
  .hidden { display:none; }
  table { width:100%; border-collapse:collapse; font-size:0.87rem; }
  th, td { border-bottom:1px solid var(--border); padding:8px; text-align:left; vertical-align:top; }
  a { color:var(--blue); }
</style>
</head>
<body>
<header>
  <div>
    <h1>FRM / FERM Experiment 1-10 Thesis Navigator</h1>
    <div class="muted">Tied to <a href="https://github.com/Atlas3DSS/frm-tools" target="_blank">Atlas3DSS/frm-tools</a> &amp; <a href="https://github.com/Atlas3DSS/unlv-masters-thesis" target="_blank">Atlas3DSS/unlv-masters-thesis</a> &middot; 127.0.0.1 local-only &middot; <code>certifies_zero_unknowns: false</code></div>
  </div>
  <div><span class="badge b-amber">0-BIT BLIND LOCK ACTIVE</span><span class="badge b-green">12 NOGOOD CUTS</span></div>
</header>
<nav>
  <button class="active" onclick="showTab('exps', this)">Experiments 1-10 (By Track &amp; FERM/FRM Subtype)</button>
  <button onclick="showTab('synth', this)">Inverse-Nogood Polytope Synthesizer (Exp 10)</button>
  <button onclick="showTab('spinouts', this)">FRM Spin-Out Repo Graph</button>
  <span style="margin-left:auto" class="muted">Filter UNLV Track:
    <select id="trackFilter" onchange="renderSidebar()"><option value="ALL">All 7 Tracks</option></select>
  </span>
</nav>
<main>
  <section id="tab-exps">
    <div class="layout">
      <div class="sidebar" id="expSidebar"></div>
      <div id="expDetail"></div>
    </div>
  </section>

  <section id="tab-synth" class="hidden">
    <div class="card">
      <h2 style="margin-top:0">Inverse-Nogood Plausible-Geometry Synthesizer (Minkowski-Weyl H-to-V + Chebyshev Margin)</h2>
      <p class="muted">Toggle any subset of our 12 proven empirical nogood cuts <code>a_r^T x &le; b_r</code> to filter the surviving complement polytope for Experiment 10.</p>
      <div class="grid2">
        <div><h3>Active Nogood Half-Spaces (H-Rep)</h3><div id="cutsList"></div></div>
        <div><h3>Surviving Plausible Geometries (V-Rep)</h3><div id="geosList"></div></div>
      </div>
    </div>
  </section>

  <section id="tab-spinouts" class="hidden">
    <div class="card">
      <h2 style="margin-top:0">Atomic Spin-Out Repository Graph (All Tied Back to Atlas3DSS/frm-tools)</h2>
      <table id="spinoutTable"></table>
    </div>
  </section>
</main>
<script>
let BOOT = null;
let CUR_EXP = 'EXP10';

function showTab(name, btn) {
  document.querySelectorAll('nav button').forEach(b => b.classList.remove('active'));
  btn.classList.add('active');
  ['exps','synth','spinouts'].forEach(t => document.getElementById('tab-'+t).classList.toggle('hidden', t !== name));
}

function renderSidebar() {
  const tf = document.getElementById('trackFilter').value;
  const items = BOOT.experiments.filter(e => tf === 'ALL' || e.tracks.includes(tf));
  if (!items.some(e => e.id === CUR_EXP) && items.length) CUR_EXP = items[0].id;
  document.getElementById('expSidebar').innerHTML = items.map(e => `
    <button class="exp-btn ${e.id===CUR_EXP?'active':''}" onclick="selectExp('${e.id}')">
      <strong>${e.id}</strong>
      <span class="badge b-blue">${e.method}</span>
      ${e.blind_lock ? '<span class="badge b-amber">BLIND LOCK</span>' : '<span class="badge b-green">OPEN</span>'}
      <span class="sub"><strong>${e.subject}</strong></span>
      <span class="sub">${e.ferm_subtype} &middot; ${e.tracks.join(', ')}</span>
    </button>
  `).join('');
  if (items.length) selectExp(CUR_EXP);
}

function selectExp(id) {
  CUR_EXP = id;
  document.querySelectorAll('.exp-btn').forEach(b => b.classList.toggle('active', b.textContent.trim().startsWith(id)));
  const e = BOOT.experiments.find(x => x.id === id);
  document.getElementById('expDetail').innerHTML = `
    <div class="card">
      <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px">
        <h2 style="margin:0">${e.title}</h2>
        <div><span class="badge b-blue">${e.ferm_subtype}</span><span class="badge b-purple">${e.tracks.join(' / ')}</span><span class="badge ${e.blind_lock?'b-amber':'b-green'}">${e.status}</span></div>
      </div>
      <p class="muted" style="margin:4px 0 10px"><strong>Subject:</strong> ${e.subject}</p>
      <p><strong>What:</strong> ${e.what}</p>
      <p><strong>Why:</strong> ${e.why}</p>
      <p><strong>How:</strong> ${e.how}</p>
      <p><strong>Where it fell out:</strong> ${e.where_it_fell_out}</p>
      <div class="unknown-box">
        <h3>WHAT I DON'T KNOW YET ([00] Open Unknowns &amp; Sealed Blind Boundaries)</h3>
        <ul>${e.what_i_dont_know_yet.map(u => `<li>${u}</li>`).join('')}</ul>
      </div>
      <div class="grid2">
        <div class="belnap"><h4 style="color:var(--green)">[10] Verified Survivors</h4><ul>${e.belnap['10_verified'].map(x=>`<li>${x}</li>`).join('')}</ul></div>
        <div class="belnap"><h4 style="color:var(--red)">[01] Verified Falsifications / Nogoods</h4><ul>${e.belnap['01_falsified'].map(x=>`<li>${x}</li>`).join('')}</ul></div>
        <div class="belnap"><h4 style="color:var(--amber)">[00] Open Unknowns / Blind Seals</h4><ul>${e.belnap['00_unknown'].map(x=>`<li>${x}</li>`).join('')}</ul></div>
        <div class="belnap"><h4 style="color:var(--purple)">[11] Unresolved Tensions</h4><ul>${e.belnap['11_tensions'].map(x=>`<li>${x}</li>`).join('')}</ul></div>
      </div>
      <details>
        <summary>Basement: Cryptographic Receipts &amp; FRM / Thesis Repo Links</summary>
        <p class="muted"><strong>Receipts:</strong> ${e.receipts.map(r=>`<code>${r}</code>`).join(' ')}</p>
        <p class="muted"><strong>Repos:</strong> ${e.repos.map(u=>`<a href="${u}" target="_blank">${u}</a>`).join(' &middot; ')}</p>
      </details>
    </div>
  `;
}

function renderCuts() {
  document.getElementById('cutsList').innerHTML = BOOT.cuts.map(c => `
    <label class="cut-row">
      <input type="checkbox" checked value="${c.id}" onchange="runSynth()" />
      <div><strong>${c.id}: ${c.name}</strong> <span class="muted">(${c.source})</span><div class="muted">${c.desc}</div></div>
    </label>
  `).join('');
}

async function runSynth() {
  const ids = Array.from(document.querySelectorAll('#cutsList input:checked')).map(i => i.value);
  const res = await fetch('/api/synthesize?cuts=' + encodeURIComponent(ids.join(',')));
  const geos = await res.json();
  document.getElementById('geosList').innerHTML = geos.map(g => `
    <div class="card" style="border-color:${g.feasible?'var(--green)':'var(--red)'};margin-bottom:10px">
      <div style="display:flex;justify-content:space-between;align-items:center;gap:8px">
        <strong>${g.id}</strong>
        <span class="badge ${g.feasible?'b-green':'b-red'}">${g.feasible ? 'SURVIVES (margin '+g.chebyshev_margin+')' : 'KILLED ('+g.violated_cuts.length+' cuts)'}</span>
      </div>
      <p class="muted" style="margin:6px 0">${g.summary}</p>
      <div class="muted"><code>chart=${g.chart_mode}</code> <code>N_k=${g.N_k}</code> <code>r=${g.adapter_rank}</code> <code>bpw=${g.est_bpw}</code> <code>kv=${g.kv_denom}</code></div>
      ${g.violated_cuts.length ? `<div style="color:var(--red);font-size:0.82rem;margin-top:4px">Violated: ${g.violated_cuts.join(', ')}</div>` : ''}
    </div>
  `).join('');
}

function renderSpinouts() {
  const rows = BOOT.spinouts.map(s => `
    <tr>
      <td><a href="https://github.com/${s.repo}" target="_blank"><code>${s.repo}</code></a></td>
      <td>${s.track}</td>
      <td><code>${s.subtype}</code></td>
      <td>${s.role}</td>
      <td><span class="badge ${s.status==='LIVE'?'b-green':'b-blue'}">${s.status}</span></td>
    </tr>
  `).join('');
  document.getElementById('spinoutTable').innerHTML =
    `<tr><th>Repository</th><th>UNLV Track</th><th>FERM/FRM Subtype</th><th>Role</th><th>Status</th></tr>` + rows;
}

async function init() {
  const res = await fetch('/api/bootstrap');
  BOOT = await res.json();
  const sel = document.getElementById('trackFilter');
  BOOT.tracks.forEach(t => {
    const opt = document.createElement('option');
    opt.value = t.id;
    opt.textContent = `${t.id}: ${t.name} (${t.method})`;
    sel.appendChild(opt);
  });
  renderSidebar();
  renderCuts();
  runSynth();
  renderSpinouts();
}
init();
</script>
</body>
</html>
"""


def build_bootstrap_payload() -> Dict[str, Any]:
    """Return full non-blind bootstrap payload for UI and CLI consumers."""
    return {
        "frm_main_repo": FRM_MAIN_REPO,
        "unlv_thesis_repo": UNLV_THESIS_REPO,
        "tracks": THESIS_TRACKS,
        "experiments": EXPERIMENTS,
        "cuts": NOGOOD_CUTS,
        "spinouts": SPINOUT_REPOS,
        "certifies_zero_unknowns": False,
    }


class ViewerHandler(http.server.BaseHTTPRequestHandler):
    """Strictly 127.0.0.1 HTTP handler serving the Experiment 1-10 navigator."""

    def _send(self, code: int, body: bytes, ctype: str) -> None:
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:
        """Serve HTML UI and JSON API endpoints."""
        parsed = urllib.parse.urlparse(self.path)
        if parsed.path in ("/", "/index.html"):
            self._send(200, HTML_PAGE.encode("utf-8"), "text/html; charset=utf-8")
            return
        if parsed.path == "/api/bootstrap":
            self._send(200, json.dumps(build_bootstrap_payload()).encode("utf-8"), "application/json")
            return
        if parsed.path == "/api/synthesize":
            qs = urllib.parse.parse_qs(parsed.query)
            raw = qs.get("cuts", [""])[0]
            cuts = [c for c in raw.split(",") if c]
            self._send(200, json.dumps(eval_polytope(cuts)).encode("utf-8"), "application/json")
            return
        self._send(404, b"not found", "text/plain")

    def log_message(self, fmt: str, *args: object) -> None:
        """Silence noisy per-request stderr access logs."""
        return


class ReusableTCPServer(socketserver.TCPServer):
    """TCPServer allowing immediate local port reuse."""

    allow_reuse_address = True


def serve_localhost(port: int = 8795) -> None:
    """Bind strictly to 127.0.0.1 and serve until interrupted."""
    with ReusableTCPServer(("127.0.0.1", port), ViewerHandler) as httpd:
        print(f"[FRM-EXPERIMENT-VIEWER] Listening strictly on http://127.0.0.1:{port}/", flush=True)
        httpd.serve_forever()
