"""Unit test untuk bfs_8puzzle.py (hanya unittest dari standard library)."""

import csv
import os
import tempfile
import unittest

import bfs_8puzzle as bp


def apply_actions(state, actions):
    """Terapkan urutan aksi pada state, untuk memverifikasi solusi BFS."""
    for action in actions:
        moves = dict(bp.get_neighbors(state))
        if action not in moves:
            raise AssertionError(f"Aksi tidak valid: {action} dari {state}")
        state = moves[action]
    return state


class TestValidation(unittest.TestCase):
    def test_valid_state(self):
        self.assertTrue(bp.validate_state(bp.GOAL_STATE))

    def test_invalid_states(self):
        bad = [
            [1, 2, 3, 4, 5, 6, 7, 8, 0],      # list, bukan tuple
            (1, 2, 3, 4, 5, 6, 7, 8),         # kurang elemen
            (1, 2, 3, 4, 5, 6, 7, 8, 8),      # duplikat
            (1, 2, 3, 4, 5, 6, 7, 8, 9),      # di luar rentang
            (1, 2, 3, 4, 5, 6, 7, 8, "0"),    # bukan integer
        ]
        for s in bad:
            with self.subTest(state=s):
                with self.assertRaises(ValueError):
                    bp.validate_state(s)
                with self.assertRaises(ValueError):
                    bp.bfs(s)


class TestSolvability(unittest.TestCase):
    def test_inversions(self):
        self.assertEqual(bp.count_inversions(bp.GOAL_STATE), 0)
        self.assertEqual(bp.count_inversions((1, 2, 3, 4, 5, 6, 8, 7, 0)), 1)

    def test_is_solvable(self):
        self.assertTrue(bp.is_solvable(bp.GOAL_STATE))
        self.assertTrue(bp.is_solvable((8, 6, 7, 2, 5, 4, 3, 0, 1)))
        self.assertFalse(bp.is_solvable((1, 2, 3, 4, 5, 6, 8, 7, 0)))


class TestNeighbors(unittest.TestCase):
    def test_corner_has_two_neighbors(self):
        actions = {a for a, _ in bp.get_neighbors(bp.GOAL_STATE)}
        self.assertEqual(actions, {"UP", "LEFT"})

    def test_edge_has_three_neighbors(self):
        self.assertEqual(len(bp.get_neighbors((1, 0, 2, 3, 4, 5, 6, 7, 8))), 3)

    def test_center_has_four_neighbors(self):
        self.assertEqual(len(bp.get_neighbors((1, 2, 3, 4, 0, 5, 6, 7, 8))), 4)

    def test_swap_correct(self):
        moves = dict(bp.get_neighbors(bp.GOAL_STATE))
        self.assertEqual(moves["LEFT"], (1, 2, 3, 4, 5, 6, 7, 0, 8))
        self.assertEqual(moves["UP"], (1, 2, 3, 4, 5, 0, 7, 8, 6))


class TestBFS(unittest.TestCase):
    def test_goal_is_zero_steps(self):
        r = bp.bfs(bp.GOAL_STATE)
        self.assertTrue(r["solved"])
        self.assertEqual(r["steps"], 0)
        self.assertEqual(r["actions"], [])
        self.assertEqual(r["states_examined"], 1)

    def test_one_step(self):
        r = bp.bfs((1, 2, 3, 4, 5, 6, 7, 0, 8))
        self.assertEqual(r["steps"], 1)
        self.assertEqual(r["actions"], ["RIGHT"])

    def test_known_optimal_depths(self):
        cases = {
            (1, 2, 3, 4, 0, 6, 7, 5, 8): 2,
            (1, 2, 3, 0, 4, 6, 7, 5, 8): 3,
            (0, 1, 3, 4, 2, 5, 7, 8, 6): 4,
        }
        for start, depth in cases.items():
            with self.subTest(start=start):
                r = bp.bfs(start)
                self.assertEqual(r["steps"], depth)
                self.assertEqual(apply_actions(start, r["actions"]), bp.GOAL_STATE)

    def test_path_consistency(self):
        start = (4, 1, 3, 7, 2, 6, 0, 5, 8)
        r = bp.bfs(start)
        self.assertEqual(r["path"][0], start)
        self.assertEqual(r["path"][-1], bp.GOAL_STATE)
        self.assertEqual(len(r["path"]), r["steps"] + 1)
        self.assertEqual(apply_actions(start, r["actions"]), bp.GOAL_STATE)

    def test_hardest_instance_31_steps(self):
        # Salah satu dari dua konfigurasi terjauh 8-puzzle (31 langkah).
        start = (8, 6, 7, 2, 5, 4, 3, 0, 1)
        r = bp.bfs(start)
        self.assertEqual(r["steps"], 31)
        self.assertEqual(apply_actions(start, r["actions"]), bp.GOAL_STATE)
        self.assertLessEqual(r["states_generated"], 181440)  # 9!/2

    def test_unsolvable(self):
        r = bp.bfs((1, 2, 3, 4, 5, 6, 8, 7, 0))
        self.assertFalse(r["solved"])
        self.assertIsNone(r["steps"])
        self.assertEqual(r["actions"], [])

    def test_custom_goal(self):
        goal = (0, 1, 2, 3, 4, 5, 6, 7, 8)
        start = (1, 0, 2, 3, 4, 5, 6, 7, 8)
        r = bp.bfs(start, goal)
        self.assertEqual(r["steps"], 1)
        self.assertEqual(r["actions"], ["LEFT"])


class TestExperimentOutput(unittest.TestCase):
    def test_benchmark_case_depths(self):
        expected = [0, 1, 3, 6, 10, 14, 18, 22, 26, 31, None]
        self.assertEqual(len(bp.TEST_CASES), len(expected))
        for (name, start), depth in zip(bp.TEST_CASES, expected):
            with self.subTest(kasus=name):
                self.assertEqual(bp.bfs(start)["steps"], depth)

    def test_run_experiment_repeats(self):
        row = bp.run_experiment("uji", (1, 2, 3, 4, 5, 6, 7, 0, 8), repeats=3)
        self.assertEqual(row["ulangan"], 3)
        self.assertLessEqual(row["waktu_min_ms"], row["waktu_ms"])
        self.assertLessEqual(row["waktu_ms"], row["waktu_max_ms"])

    def test_run_experiment_metrics(self):
        row = bp.run_experiment("uji", (1, 2, 3, 4, 5, 6, 7, 0, 8))
        self.assertEqual(row["status"], "Solved")
        self.assertEqual(row["langkah"], 1)
        self.assertGreaterEqual(row["waktu_ms"], 0)
        self.assertGreater(row["memori_puncak_kb"], 0)

    def test_write_csv(self):
        rows = [bp.run_experiment("uji", bp.GOAL_STATE)]
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, "out", "hasil.csv")
            bp.write_csv(rows, path)
            with open(path, encoding="utf-8") as f:
                data = list(csv.DictReader(f))
        self.assertEqual(list(data[0].keys()), bp.CSV_FIELDS)
        self.assertEqual(data[0]["langkah"], "0")

    def test_write_log(self):
        rows = [bp.run_experiment("uji", (1, 2, 3, 4, 5, 6, 7, 0, 8))]
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, "log.txt")
            bp.write_log(rows, bp.format_table(rows), path, "a", "b")
            with open(path, encoding="utf-8") as f:
                text = f.read()
        self.assertIn("[uji]", text)
        self.assertIn("RINGKASAN", text)


class TestDemoCLI(unittest.TestCase):
    def test_parse_state_formats(self):
        expected = (1, 2, 3, 4, 0, 5, 6, 7, 8)
        for text in ("123405678", "1,2,3,4,0,5,6,7,8", "1 2 3 4 0 5 6 7 8"):
            with self.subTest(text=text):
                self.assertEqual(bp.parse_state(text), expected)

    def test_parse_state_invalid(self):
        for text in ("12345678", "123456788", "12345678a", ""):
            with self.subTest(text=text):
                with self.assertRaises(ValueError):
                    bp.parse_state(text)

    def test_main_demo_and_invalid(self):
        import contextlib
        import io
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            self.assertEqual(bp.main(["--demo", "123456708"]), 0)
            self.assertEqual(bp.main(["--demo", "123456870"]), 0)
            self.assertEqual(bp.main(["--demo", "999"]), 1)
        out = buf.getvalue()
        self.assertIn("Solusi ditemukan: 1 langkah", out)
        self.assertIn("TIDAK solvable", out)
        self.assertIn("Input tidak valid", out)


if __name__ == "__main__":
    unittest.main()
