# RelayOps — verifiable multi-agent operations triage

Built for the Zyrelyx Global AI Hackathon (Dec 1–31, 2026).

RelayOps turns an operational goal plus live signals into a cited, safety-checked
action plan. Four specialised agents cooperate over a shared trace:

```
Goal + signals
  -> Planner    decomposes the goal into a task DAG
  -> Scout      TF-IDF retrieval over runbooks, returns citation ids
  -> Executor   threshold analysis + checklist + stakeholder update (read-only tools)
  -> Verifier   independent gate: citations, destructive-action guardrail, completeness
  -> SQLite     every run and trace event persisted for audit / replay
```

## Why it is not a prompt wrapper
- Deterministic, inspectable orchestration with a step budget and structured traces.
- Retrieval returns provenance (runbook ids); the verifier rejects uncited output.
- Destructive or financial actions are refused and escalated to a human.
- Zero external dependencies and no API key: it runs anywhere Python 3.11+ runs.
  An LLM can be plugged in behind the Planner interface without changing the
  tool/verifier contracts.

## Run it
```bash
python3 -m relayops.server          # web UI + API on :8000 (PORT env to change)
python3 -m relayops.cli "API latency spike after deploy" '{"p95_latency_ms":2600,"error_rate_pct":3.4}'
python3 -m unittest discover -s tests -v
```

## API
- `GET /` web UI · `GET /api/health` · `GET /api/runs`
- `POST /api/run {"goal": "...", "signals": {"error_rate_pct": 3.4}}`

## Deploy
`Dockerfile` included; `render.yaml` for one-click Render deployment.
Health check: `GET /api/health` -> `{"status":"ok"}`.

## Licence
MIT. Third-party components: none (Python standard library only).
