"""Zero-dependency web UI + JSON API (stdlib http.server)."""
from __future__ import annotations

import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from .core import Memory, RelayOps

APP = RelayOps(Memory(os.environ.get("RELAYOPS_DB", "relayops.db")))

PAGE = """<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>RelayOps — verifiable multi-agent triage</title>
<style>body{font-family:system-ui;margin:0;background:#0b1020;color:#e8ecf8}
main{max-width:880px;margin:auto;padding:32px 20px}h1{font-size:40px;margin:0}
.sub{color:#9fb0d8}.card{background:#141b33;border:1px solid #26325c;border-radius:16px;padding:20px;margin:18px 0}
textarea,input{width:100%;box-sizing:border-box;background:#0b1020;color:#fff;border:1px solid #33427a;border-radius:10px;padding:12px;margin:6px 0}
button{background:#5b8cff;color:#fff;border:0;border-radius:10px;padding:12px 22px;font-weight:700;cursor:pointer}
pre{white-space:pre-wrap;word-break:break-word;background:#0b1020;padding:14px;border-radius:10px;overflow:auto}
.badge{display:inline-block;background:#1d2a52;padding:4px 10px;border-radius:999px;margin-right:6px}</style></head>
<body><main><h1>RelayOps</h1><p class="sub">Planner → Scout → Executor → Verifier.
Every run is traced, cited and safety-checked before it reaches a human.</p>
<div class="card"><label>Goal<textarea id="goal" rows="3">API p95 latency spiked after deploy and error rate is climbing; triage it</textarea></label>
<label>Signals (JSON)<input id="signals" value='{"p95_latency_ms":2600,"error_rate_pct":3.4,"queue_backlog":1200}'></label>
<button onclick="run()">Run agents</button> <span id="status"></span></div>
<div class="card" id="out" hidden></div></main>
<script>
async function run(){status.textContent='agents working…';
 const r=await fetch('/api/run',{method:'POST',headers:{'Content-Type':'application/json'},
 body:JSON.stringify({goal:goal.value,signals:JSON.parse(signals.value||'{}')})});
 const d=await r.json();status.textContent='';
 out.hidden=false;out.innerHTML='<span class="badge">severity: '+d.severity+'</span>'+
 '<span class="badge">verified: '+d.verification.passed+'</span><span class="badge">'+d.latency_ms+' ms</span>'+
 '<h3>Stakeholder update</h3><p>'+d.stakeholder_update+'</p><h3>Checklist</h3><ol>'+
 d.checklist.map(s=>'<li>'+s+'</li>').join('')+'</ol><h3>Trace</h3><pre>'+
 d.trace.map(e=>e.seq+'. '+e.agent+' — '+e.event).join('\\n')+'</pre>';}
</script></body></html>"""


class Handler(BaseHTTPRequestHandler):
    def _send(self, code, body, ctype="application/json"):
        data = body if isinstance(body, bytes) else body.encode()
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.path == "/":
            self._send(200, PAGE, "text/html; charset=utf-8")
        elif self.path == "/api/health":
            self._send(200, json.dumps({"status": "ok", "service": "relayops"}))
        elif self.path == "/api/runs":
            self._send(200, json.dumps({"runs": APP.memory.list_runs()}))
        else:
            self._send(404, json.dumps({"error": "not found"}))

    def do_POST(self):
        if self.path != "/api/run":
            return self._send(404, json.dumps({"error": "not found"}))
        try:
            length = min(int(self.headers.get("Content-Length", 0)), 65536)
            payload = json.loads(self.rfile.read(length) or b"{}")
            goal = str(payload.get("goal", "")).strip()
            if not goal:
                return self._send(400, json.dumps({"error": "goal is required"}))
            result = APP.run(goal, payload.get("signals") or {})
            self._send(200, json.dumps(result))
        except Exception as exc:  # surface, never swallow
            self._send(500, json.dumps({"error": str(exc)}))

    def log_message(self, *args):
        pass


def main():
    port = int(os.environ.get("PORT", "8000"))
    print(f"RelayOps on http://0.0.0.0:{port}")
    ThreadingHTTPServer(("0.0.0.0", port), Handler).serve_forever()


if __name__ == "__main__":
    main()
