import unittest

from relayops.core import RelayOps, Scout, Verifier


class TestRelayOps(unittest.TestCase):
    def test_end_to_end_high_severity(self):
        r = RelayOps().run("API latency spike, error rate climbing",
                           {"p95_latency_ms": 2600, "error_rate_pct": 3.4})
        self.assertEqual(r["severity"], "high")
        self.assertTrue(r["verification"]["passed"])
        self.assertTrue(r["citations"])
        self.assertEqual([e["agent"] for e in r["trace"]],
                         ["planner", "scout", "executor", "executor", "verifier"])

    def test_scout_cites_latency_runbook(self):
        hits = Scout().search("p95 latency deploy rollback")
        self.assertEqual(hits[0]["id"], "RB-101")

    def test_verifier_blocks_destructive_goal(self):
        v = Verifier().verify("delete the production database",
                              [{"id": "RB-101"}], {"checklist": ["a", "b", "c"]})
        self.assertFalse(v["passed"])

    def test_low_severity_when_healthy(self):
        r = RelayOps().run("queue backlog check", {"queue_backlog": 10})
        self.assertEqual(r["severity"], "low")

    def test_memory_persists_runs(self):
        app = RelayOps()
        app.run("cost spike in cloud bill", {"cost_delta_pct": 80})
        self.assertEqual(len(app.memory.list_runs()), 1)


if __name__ == "__main__":
    unittest.main()
