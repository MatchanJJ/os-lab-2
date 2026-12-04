import unittest

from bankers import safe_sequence
from scheduling import fcfs, metrics, round_robin

PROCS = [("P1", 0, 5), ("P2", 1, 3), ("P3", 2, 1), ("P4", 3, 2), ("P5", 4, 3)]


def averages(procs, completion):
    rows = metrics(procs, completion)
    return sum(r[5] for r in rows) / len(rows), sum(r[4] for r in rows) / len(rows)


class SchedulingTest(unittest.TestCase):
    def test_fcfs(self):
        gantt, completion = fcfs(PROCS)
        self.assertEqual([g[0] for g in gantt], ["P1", "P2", "P3", "P4", "P5"])
        self.assertEqual(averages(PROCS, completion), (4.6, 7.4))

    def test_fcfs_idle_gap(self):
        gantt, _ = fcfs([("P1", 2, 3)])
        self.assertEqual(gantt, [("idle", 0, 2), ("P1", 2, 5)])

    def test_round_robin(self):
        gantt, completion = round_robin(PROCS, 2)
        self.assertEqual(
            [g[0] for g in gantt],
            ["P1", "P2", "P3", "P1", "P4", "P5", "P2", "P1", "P5"],
        )
        self.assertEqual(completion, {"P1": 13, "P2": 12, "P3": 5, "P4": 9, "P5": 14})

    def test_round_robin_idle_gap(self):
        gantt, _ = round_robin([("P1", 0, 1), ("P2", 4, 2)], 4)
        self.assertEqual(gantt, [("P1", 0, 1), ("idle", 1, 4), ("P2", 4, 6)])


class BankersTest(unittest.TestCase):
    # Classic textbook example (5 processes, 3 resources).
    ALLOC = [[0, 1, 0], [2, 0, 0], [3, 0, 2], [2, 1, 1], [0, 0, 2]]
    MAX = [[7, 5, 3], [3, 2, 2], [9, 0, 2], [2, 2, 2], [4, 3, 3]]

    def test_safe(self):
        need, seq = safe_sequence(self.ALLOC, self.MAX, [3, 3, 2])
        self.assertEqual(need[0], [7, 4, 3])
        self.assertEqual(seq, [1, 3, 4, 0, 2])

    def test_unsafe(self):
        _, seq = safe_sequence(self.ALLOC, self.MAX, [0, 0, 0])
        self.assertIsNone(seq)


if __name__ == "__main__":
    unittest.main()
