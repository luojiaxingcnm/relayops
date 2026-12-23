# Devpost submission copy (paste-ready)

**Project name:** RelayOps
**Tagline:** Verifiable multi-agent operations triage — cited, checked, traceable.

## Inspiration
On-call triage is slow and unauditable: a chatbot suggests actions, nobody can
see why, and a destructive suggestion can slip through.

## What it does
RelayOps takes an operational goal plus live signals and returns a cited,
safety-checked action plan: severity, runbook citations, checklist, stakeholder
update, verification verdict and a full agent trace.

## How we built it
Four specialised agents — Planner (task DAG), Scout (TF-IDF retrieval with
citation ids), Executor (read-only threshold tools), Verifier (independent
policy gate) — orchestrated with a step budget and persisted to SQLite.
Zero external dependencies; web UI + JSON API + CLI; Docker/Render deploy.

## Challenges
Making agent output auditable: provenance for every claim, a verifier that can
fail the run, and guardrails that escalate destructive/financial actions.

## Accomplishments
End-to-end run in milliseconds, 5 passing unit tests, health-checked deployment,
66-second walkthrough video, MIT licence.

## What's next
LLM planner plugin, Postgres memory, live metrics connectors, approval workflow.

## Built with
python, sqlite, docker, multi-agent orchestration, tf-idf

## Links to fill at submission
- Try it out: <live deployment URL>
- Source: <public GitHub repo URL>
- Video: demo/relayops-demo.mp4 (upload to YouTube/Vimeo, paste link)
