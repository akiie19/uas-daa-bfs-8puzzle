import contextlib
import csv
import io
import os
import tempfile
import unittest

import bfs_8puzzle as bp


def apply_actions(state, actions):
    for action in actions:
        moves = dict(bp.get_neighbors(state))
        if action not in moves:
            raise AssertionError(f"Aksi tidak valid: {action} dari {state}")
        state = moves[action]
    return state


class TestRepresentasiState(unittest.TestCase):
    def test_state_valid(self):
        self.assertTrue(bp.validate_state(bp.GOAL_STATE))

    def test_state_tidak_valid(self):
        bad = [
            [1, 2, 3, 4, 5, 6, 7, 8, 0],
            (1, 2, 3, 4, 5, 6, 7, 8),
            (1, 2, 3, 4, 5, 6, 7, 8, 8),
            (1, 2, 3, 4, 5, 6, 7, 8, 9),
            (1, 2, 3, 4, 5, 6, 7, 8, "0"),
            (1, 2, 3, 4, 5, 6, 7, 8, False),
        ]
        for s in bad:
            with self.subTest(state=s):
                with self.assertRaises(ValueError):
                    bp.bfs(s)


class TestPosisiKosongDanNeighbors(unittest.TestCase):
    def test_find_blank(self):
        self.assertEqual(bp.find_blank(bp.GOAL_STATE), (2, 2))
        self.assertEqual(bp.find_blank((1, 2, 3, 4, 0, 5, 6, 7, 8)), (1, 1))

    def test_jumlah_neighbors_sudut_tepi_tengah(self):
        self.assertEqual(len(bp.get_neighbors(bp.GOAL_STATE)), 2)
        self.assertEqual(len(bp.get_neighbors((1, 0, 2, 3, 4, 5, 6, 7, 8))), 3)
        self.assertEqual(len(bp.get_neighbors((1, 2, 3, 4, 0, 5, 6, 7, 8))), 4)

    def test_gerakan_menukar_kotak_kosong(self):
        moves = dict(bp.get_neighbors(bp.GOAL_STATE))
        self.assertEqual(set(moves), {"UP", "LEFT"})
        self.assertEqual(moves["LEFT"], (1, 2, 3, 4, 5, 6, 7, 0, 8))
        self.assertEqual(moves["UP"], (1, 2, 3, 4, 5, 0, 7, 8, 6))


class TestSolvability(unittest.TestCase):
    def test_inversi(self):
        self.assertEqual(bp.count_inversions(bp.GOAL_STATE), 0)
        self.assertEqual(bp.count_inversions((1, 2, 3, 4, 5, 6, 8, 7, 0)), 1)

    def test_is_solvable(self):
        self.assertTrue(bp.is_solvable((8, 6, 7, 2, 5, 4, 3, 0, 1)))
        self.assertFalse(bp.is_solvable((1, 2, 3, 4, 5, 6, 8, 7, 0)))


class TestBFS(unittest.TestCase):
    def test_initial_sama_dengan_goal(self):
        r = bp.bfs(bp.GOAL_STATE)
        self.assertTrue(r["solved"])
        self.assertEqual(r["steps"], 0)
        self.assertEqual(r["states_examined"], 1)
        self.assertEqual(r["states_discovered"], 1)
        self.assertEqual(r["max_queue_size"], 1)

    def test_solusi_valid_dan_optimal(self):
        cases = {
            (1, 2, 3, 4, 5, 6, 7, 0, 8): 1,
            (1, 2, 3, 0, 4, 6, 7, 5, 8): 3,
            (4, 1, 3, 7, 2, 6, 0, 5, 8): 6,
        }
        for start, depth in cases.items():
            with self.subTest(start=start):
                r = bp.bfs(start)
                self.assertEqual(r["steps"], depth)
                self.assertEqual(r["path"][0], start)
                self.assertEqual(r["path"][-1], bp.GOAL_STATE)
                self.assertGreaterEqual(r["states_discovered"], r["states_examined"])
                self.assertGreaterEqual(r["max_queue_size"], 1)
                self.assertEqual(apply_actions(start, r["actions"]), bp.GOAL_STATE)

    def test_kasus_terjauh_31_langkah(self):
        start = (8, 6, 7, 2, 5, 4, 3, 0, 1)
        r = bp.bfs(start)
        self.assertEqual(r["steps"], 31)
        self.assertEqual(r["states_discovered"], 181440)
        self.assertEqual(r["max_queue_size"], 25134)
        self.assertEqual(apply_actions(start, r["actions"]), bp.GOAL_STATE)

    def test_tidak_solvable(self):
        r = bp.bfs((1, 2, 3, 4, 5, 6, 8, 7, 0))
        self.assertFalse(r["solved"])
        self.assertIsNone(r["steps"])
        self.assertEqual(r["states_examined"], 0)
        self.assertEqual(r["states_discovered"], 0)
        self.assertEqual(r["max_queue_size"], 0)


class TestPengujianEmpiris(unittest.TestCase):
    def test_langkah_tiap_konfigurasi(self):
        expected = [0, 1, 3, 6, 10, 14, 18, 22, 26, 31, None]
        self.assertEqual(len(bp.TEST_CASES), len(expected))
        for (name, start), depth in zip(bp.TEST_CASES, expected):
            with self.subTest(kasus=name):
                self.assertEqual(bp.bfs(start)["steps"], depth)

    def test_run_experiment(self):
        row = bp.run_experiment("uji", (1, 2, 3, 4, 5, 6, 7, 0, 8), repeats=3)
        self.assertEqual(row["solusi_ditemukan"], "Ya")
        self.assertEqual(row["langkah_solusi"], 1)
        self.assertEqual(row["inversi"], 0)
        self.assertGreaterEqual(row["state_ditemukan"], row["state_diperiksa"])
        self.assertGreaterEqual(row["queue_puncak"], 1)
        self.assertEqual(len(row["_times_ms"]), 3)
        self.assertGreater(row["memori_kb"], 0)

    def test_write_csv_dan_log(self):
        rows = [bp.run_experiment("uji", (1, 2, 3, 4, 5, 6, 7, 0, 8), repeats=1)]
        with tempfile.TemporaryDirectory() as d:
            csv_path = os.path.join(d, "out", "hasil.csv")
            log_path = os.path.join(d, "out", "log.txt")
            bp.write_csv(rows, csv_path)
            bp.write_log(rows, bp.format_table(rows), log_path, "a", "b")
            with open(csv_path, encoding="utf-8") as f:
                data = list(csv.DictReader(f))
            with open(log_path, encoding="utf-8") as f:
                log = f.read()
        self.assertEqual(list(data[0].keys()), bp.CSV_FIELDS)
        self.assertEqual(data[0]["langkah_solusi"], "1")
        self.assertIn("[uji]", log)
        self.assertIn("Urutan langkah  : RIGHT", log)

    def test_write_charts(self):
        rows = [
            bp.run_experiment("K01", bp.GOAL_STATE, repeats=1),
            bp.run_experiment("K03", (1, 2, 3, 0, 4, 6, 7, 5, 8), repeats=1),
        ]
        with tempfile.TemporaryDirectory() as d:
            paths = bp.write_charts(rows, d)
            for p in paths:
                self.assertTrue(os.path.exists(p))


class TestDemo(unittest.TestCase):
    def test_parse_state(self):
        expected = (1, 2, 3, 0, 4, 6, 7, 5, 8)
        self.assertEqual(bp.parse_state("123046758"), expected)
        self.assertEqual(bp.parse_state("1,2,3,0,4,6,7,5,8"), expected)
        self.assertEqual(bp.parse_state("1 2 3 _ 4 6 7 5 8"), expected)
        for text in ("12345678", "123456788", "12345678a", ""):
            with self.subTest(text=text):
                with self.assertRaises(ValueError):
                    bp.parse_state(text)

    def test_main_demo(self):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            self.assertEqual(bp.main(["--demo", "123456708"]), 0)
            self.assertEqual(bp.main(["--demo", "123456870"]), 0)
            self.assertEqual(bp.main(["--demo", "999"]), 1)
        out = buf.getvalue()
        self.assertIn("Solusi ditemukan: 1 langkah", out)
        self.assertIn("Tidak solvable", out)
        self.assertIn("Input tidak valid", out)


if __name__ == "__main__":
    unittest.main()
