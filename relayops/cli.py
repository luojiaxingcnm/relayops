"""CLI: python -m relayops.cli "goal" '{"error_rate_pct": 3}'"""
import json
import sys

from .core import RelayOps


def main(argv=None):
    argv = argv if argv is not None else sys.argv[1:]
    goal = argv[0] if argv else "API latency spike after deploy; triage it"
    signals = json.loads(argv[1]) if len(argv) > 1 else {"p95_latency_ms": 2600, "error_rate_pct": 3.4}
    print(json.dumps(RelayOps().run(goal, signals), indent=2))


if __name__ == "__main__":
    main()
