"""PCCAS public demo — synthetic examples only.

This web interface exposes the existing educational modules without accepting
real passwords, credential records, uploaded files, or authentication targets.
"""
from __future__ import annotations

import json
import tempfile
from pathlib import Path

from flask import Flask, jsonify, render_template_string
from main import run_demo

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 16 * 1024

PAGE = r"""
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="theme-color" content="#0b1220">
  <title>PCCAS | Password Security Lab</title>
  <style>
    :root{color-scheme:dark;--bg:#080d18;--panel:#111a2b;--line:#26364e;--muted:#9aabc3;--text:#edf4ff;--cyan:#53d8e8;--violet:#9a8cff;--green:#70e0ad}
    *{box-sizing:border-box}body{margin:0;background:radial-gradient(ellipse at 12% 0%,#142b46 0,transparent 42%),var(--bg);color:var(--text);font:15px/1.6 Inter,ui-sans-serif,system-ui,-apple-system,Segoe UI,sans-serif}
    .wrap{width:min(1100px,92vw);margin:auto;padding:44px 0 60px}.top{display:flex;align-items:center;justify-content:space-between;gap:16px;margin-bottom:56px}
    .brand{font-weight:800;letter-spacing:.18em;color:var(--cyan)}.status{border:1px solid #295844;color:var(--green);padding:6px 11px;border-radius:999px;font-size:12px}
    .eyebrow{color:var(--cyan);text-transform:uppercase;letter-spacing:.18em;font-size:12px;font-weight:700}
    h1{font-size:clamp(38px,7vw,68px);line-height:1.02;letter-spacing:-.045em;margin:14px 0}.lead{max-width:720px;color:var(--muted);font-size:17px}
    .actions{display:flex;flex-wrap:wrap;align-items:center;gap:12px;margin:28px 0 12px}
    button{border:0;border-radius:12px;padding:13px 19px;background:linear-gradient(100deg,#38c9dc,#7e8cff);color:#07111d;font-weight:800;font-size:14px;cursor:pointer}
    button:disabled{opacity:.6;cursor:wait}.subnote{font-size:12px;color:var(--muted)}
    .grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px;margin:38px 0}
    .card,.result{background:linear-gradient(150deg,#141f32,#0e1727);border:1px solid var(--line);border-radius:18px;padding:20px}
    .card .num{font-size:24px;color:var(--cyan);font-weight:800}.card h3{margin:7px 0 4px;font-size:16px}.card p{margin:0;color:var(--muted);font-size:13px}
    h2{font-size:23px;letter-spacing:-.02em;margin:0 0 12px}.section{margin-top:42px}.section p{color:var(--muted)}
    .result{margin-top:18px;display:none}.result-head{display:flex;justify-content:space-between;gap:12px;align-items:center}
    pre{white-space:pre-wrap;overflow-wrap:anywhere;background:#080e19;border:1px solid #202e43;border-radius:12px;padding:16px;color:#cde5ff;max-height:520px;overflow:auto;font-size:12px}
    .pill{display:inline-block;border:1px solid var(--line);border-radius:999px;padding:5px 10px;color:#c5d5ec;font-size:12px;margin:4px 5px 0 0}
    footer{border-top:1px solid var(--line);margin-top:50px;padding-top:20px;color:var(--muted);font-size:12px}
    a{color:var(--cyan)}@media(max-width:700px){.grid{grid-template-columns:1fr}.top{margin-bottom:38px}.wrap{padding-top:25px}}
  </style>
</head>
<body>
  <main class="wrap">
    <div class="top"><div class="brand">PCCAS / SECURITY LAB</div><div class="status" id="health">CHECKING DEMO STATUS</div></div>
    <div class="eyebrow">Educational credential-security toolkit</div>
    <h1>Understand password risk.<br><span style="color:var(--cyan)">Defensively.</span></h1>
    <p class="lead">Explore password-policy checks, hash-format clues, lockout concepts and mock credential-risk indicators through a repeatable, synthetic demonstration.</p>
    <div class="actions"><button id="run" onclick="runDemo()">Run full synthetic demo →</button><span class="subnote">No account login attempts. No real credentials. No password entry.</span></div>
    <div>
      <span class="pill">Python</span><span class="pill">Flask</span><span class="pill">Defensive education</span><span class="pill">Synthetic data only</span>
    </div>
    <section class="grid" aria-label="Project modules">
      <article class="card"><div class="num">01</div><h3>Password analysis</h3><p>Reviews a fixed synthetic sample and explains the limits of its estimated strength rating.</p></article>
      <article class="card"><div class="num">02</div><h3>Policy validation</h3><p>Checks sample characteristics against local length and character-category rules.</p></article>
      <article class="card"><div class="num">03</div><h3>Hash-format hints</h3><p>Uses length and hexadecimal structure to give explicitly heuristic format clues.</p></article>
      <article class="card"><div class="num">04</div><h3>Lockout simulation</h3><p>Illustrates a defensive lockout policy without generating or testing password guesses.</p></article>
      <article class="card"><div class="num">05</div><h3>Mock credential lab</h3><p>Evaluates placeholder risk labels and MFA flags; it does not read OS credential stores.</p></article>
      <article class="card"><div class="num">06</div><h3>Report generation</h3><p>Creates a temporary JSON and text report for the demonstration response.</p></article>
    </section>
    <section class="section">
      <h2>Run the project demonstration</h2>
      <p>Select the button above to execute the actual PCCAS Python modules with built-in synthetic fixtures. The results below are generated by the project backend.</p>
      <div class="result" id="result">
        <div class="result-head"><h2>Execution results</h2><span class="status">COMPLETED</span></div>
        <pre id="output" aria-live="polite"></pre>
      </div>
      <p id="error" role="alert" style="color:#ff9e9e"></p>
    </section>
    <section class="section">
      <h2>Safety and limitations</h2>
      <p>This is a public educational showcase, not a production password-strength service. The interface does not ask visitors to type a password, upload a hash, submit account data, or connect an authentication target. Hash labels are not cryptographic verification, and theoretical search-space figures are not cracking benchmarks.</p>
    </section>
    <footer>© PCCAS · Password Cracking &amp; Credential Attack Suite · Synthetic educational demo only</footer>
  </main>
<script>
async function checkHealth(){
  const el=document.getElementById("health");
  try{
    const r=await fetch("/health");
    if(!r.ok) throw new Error("Backend unavailable");
    el.textContent="BACKEND ONLINE";
  }catch(e){el.textContent="STATUS UNKNOWN";}
}
async function runDemo(){
  const btn=document.getElementById("run"), box=document.getElementById("result");
  const out=document.getElementById("output"), err=document.getElementById("error");
  btn.disabled=true;btn.textContent="Running demo…";err.textContent="";box.style.display="block";out.textContent="Executing synthetic educational modules…";
  try{
    const response=await fetch("/api/run-demo",{method:"POST",headers:{"Content-Type":"application/json"},body:"{}"});
    const data=await response.json();
    if(!response.ok) throw new Error(data.error||"Demo failed");
    out.textContent=JSON.stringify(data,null,2);
  }catch(e){out.textContent="";err.textContent=e.message;}
  finally{btn.disabled=false;btn.textContent="Run full synthetic demo →";}
}
checkHealth();
</script>
</body>
</html>
"""


@app.after_request
def add_security_headers(response):
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["Referrer-Policy"] = "no-referrer"
    response.headers["Content-Security-Policy"] = (
        "default-src 'self'; script-src 'self' 'unsafe-inline'; "
        "style-src 'self' 'unsafe-inline'; connect-src 'self'; "
        "img-src 'self' data:; object-src 'none'; base-uri 'self'; "
        "frame-ancestors 'none'"
    )
    return response


@app.get("/")
def index():
    return render_template_string(PAGE)


@app.get("/health")
def health():
    return jsonify({"status": "ok", "project": "PCCAS", "mode": "synthetic-demo"})


@app.post("/api/run-demo")
def api_run_demo():
    try:
        with tempfile.TemporaryDirectory(prefix="pccas-demo-") as temp_dir:
            result = run_demo(output_dir=temp_dir)
            json_report = Path(result["reports"]["json_report"]).read_text(
                encoding="utf-8"
            )
            text_report = Path(result["reports"]["text_report"]).read_text(
                encoding="utf-8"
            )
            return jsonify({
                "status": "success",
                "mode": "synthetic educational demo",
                "summary": {
                    "project": result["project"],
                    "password_rating": result["password_rating"],
                    "policy_passed": result["policy_passed"],
                    "hash_format_hint": result["hash_format_guess"],
                    "simulation": result["simulation"],
                },
                "modules": result["additional_modules"],
                "generated_reports": {
                    "json": json.loads(json_report),
                    "text_preview": text_report[:6000],
                },
                "safety_note": (
                    "Synthetic data only. No real credentials, account "
                    "stores, password guesses, or login attempts are used."
                ),
            })
    except Exception:
        app.logger.exception("PCCAS demo execution failed")
        return jsonify({"error": "The demo could not be completed. Check service logs."}), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
