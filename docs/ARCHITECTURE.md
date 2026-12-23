# Architecture
Planner (DAG) -> Scout (TF-IDF + citations) -> Executor (safe tools) ->
Verifier (policy gate) -> SQLite trace store. Step budget caps runaway loops;
every event is persisted with sequence, agent, payload and timestamp.
Failure modes: no citation -> verifier fails the run; destructive goal ->
escalated; malformed signals -> ignored unless numeric; step budget -> hard stop.
Scaling: stateless HTTP layer, SQLite can be swapped for Postgres behind Memory.
