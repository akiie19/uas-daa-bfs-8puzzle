"""
Analysis of BFS for the 8-Puzzle Problem (UAS Desain dan Analisis Algoritma).

Implementasi Breadth-First Search (BFS) murni berbasis Python CLI untuk
menyelesaikan 8-Puzzle, beserta pengujian empiris terukur:
waktu eksekusi, jumlah langkah solusi, jumlah state diperiksa, dan memori.

Hanya menggunakan Python standard library (tanpa library eksternal).

Representasi state: tuple 1 dimensi berisi 9 integer unik 0..8,
di mana 0 adalah kotak kosong.

Penggunaan:
    python bfs_8puzzle.py
Menghasilkan:
    output/hasil_pengujian_bfs.csv
    output/log_eksekusi.txt
"""

import csv
import os
import platform
import sys
import time
import tracemalloc
from collections import deque
from datetime import datetime

GOAL_STATE = (1, 2, 3, 4, 5, 6, 7, 8, 0)
BOARD_SIZE = 3

OUTPUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
CSV_PATH = os.path.join(OUTPUT_DIR, "hasil_pengujian_bfs.csv")
LOG_PATH = os.path.join(OUTPUT_DIR, "log_eksekusi.txt")

# Arah gerak kotak kosong: (nama, delta_baris, delta_kolom)
MOVES = (
    ("UP", -1, 0),
    ("DOWN", 1, 0),
    ("LEFT", 0, -1),
    ("RIGHT", 0, 1),
)

# Kasus uji empiris (nama, state awal), diurutkan dari mudah ke sulit.
TEST_CASES = [
    ("K01_goal", (1, 2, 3, 4, 5, 6, 7, 8, 0)),
    ("K02_sangat_mudah", (1, 2, 3, 4, 5, 6, 7, 0, 8)),
    ("K03_mudah", (1, 2, 3, 4, 0, 6, 7, 5, 8)),
    ("K04_mudah", (1, 2, 3, 0, 4, 6, 7, 5, 8)),
    ("K05_sedang", (0, 1, 3, 4, 2, 5, 7, 8, 6)),
    ("K06_sedang", (4, 1, 3, 7, 2, 6, 0, 5, 8)),
    ("K07_sedang", (1, 3, 6, 5, 0, 2, 4, 7, 8)),
    ("K08_sulit", (8, 1, 3, 4, 0, 2, 7, 6, 5)),
    ("K09_sulit", (6, 4, 7, 8, 5, 0, 3, 2, 1)),
    ("K10_terberat", (8, 6, 7, 2, 5, 4, 3, 0, 1)),
    ("K11_tidak_solvable", (1, 2, 3, 4, 5, 6, 8, 7, 0)),
]


# ---------------------------------------------------------------------------
# Fungsi inti 8-Puzzle
# ---------------------------------------------------------------------------
def validate_state(state):
    """Pastikan state berupa tuple 9 integer unik 0..8. Raise ValueError jika tidak."""
    if not isinstance(state, tuple):
        raise ValueError("State harus berupa tuple.")
    if len(state) != BOARD_SIZE * BOARD_SIZE:
        raise ValueError("State harus berisi tepat 9 elemen.")
    if not all(isinstance(x, int) and not isinstance(x, bool) for x in state):
        raise ValueError("Semua elemen state harus integer.")
    if sorted(state) != list(range(9)):
        raise ValueError("State harus berisi integer unik 0 sampai 8.")
    return True


def count_inversions(state):
    """Hitung jumlah inversi (pasangan terbalik) tanpa menghitung kotak kosong."""
    tiles = [x for x in state if x != 0]
    inv = 0
    for i in range(len(tiles)):
        for j in range(i + 1, len(tiles)):
            if tiles[i] > tiles[j]:
                inv += 1
    return inv


def is_solvable(state, goal=GOAL_STATE):
    """Pada papan 3x3, state dapat mencapai goal jika paritas inversinya sama."""
    return count_inversions(state) % 2 == count_inversions(goal) % 2


def get_neighbors(state):
    """Kembalikan list (aksi, state_baru) yang valid dari state saat ini."""
    neighbors = []
    zero = state.index(0)
    row, col = divmod(zero, BOARD_SIZE)
    for action, dr, dc in MOVES:
        nr, nc = row + dr, col + dc
        if 0 <= nr < BOARD_SIZE and 0 <= nc < BOARD_SIZE:
            target = nr * BOARD_SIZE + nc
            new_state = list(state)
            new_state[zero], new_state[target] = new_state[target], new_state[zero]
            neighbors.append((action, tuple(new_state)))
    return neighbors


def reconstruct_path(parents, goal):
    """Bangun ulang urutan aksi dan state dari dictionary parent."""
    actions = []
    states = [goal]
    current = goal
    while parents[current] is not None:
        prev, action = parents[current]
        actions.append(action)
        states.append(prev)
        current = prev
    actions.reverse()
    states.reverse()
    return actions, states


def bfs(start, goal=GOAL_STATE):
    """
    BFS murni (graph search) dari start ke goal.

    Mengembalikan dict:
        solved          : bool
        actions         : list aksi kotak kosong (UP/DOWN/LEFT/RIGHT)
        path            : list state dari start sampai goal
        steps           : jumlah langkah solusi (None jika tidak solvable)
        states_examined : jumlah state yang dikeluarkan dari antrian & diperiksa
        states_generated: jumlah state unik yang pernah ditemukan
        max_frontier    : ukuran maksimum antrian selama pencarian
    """
    validate_state(start)
    validate_state(goal)

    result = {
        "solved": False,
        "actions": [],
        "path": [],
        "steps": None,
        "states_examined": 0,
        "states_generated": 1,
        "max_frontier": 1,
    }

    if not is_solvable(start, goal):
        result["states_generated"] = 0
        result["max_frontier"] = 0
        return result

    frontier = deque([start])
    parents = {start: None}  # juga berfungsi sebagai himpunan visited

    while frontier:
        state = frontier.popleft()
        result["states_examined"] += 1

        if state == goal:
            actions, path = reconstruct_path(parents, state)
            result.update(solved=True, actions=actions, path=path, steps=len(actions))
            break

        for action, nxt in get_neighbors(state):
            if nxt not in parents:
                parents[nxt] = (state, action)
                frontier.append(nxt)

        if len(frontier) > result["max_frontier"]:
            result["max_frontier"] = len(frontier)

    result["states_generated"] = len(parents)
    return result


def format_board(state):
    """Format state menjadi papan 3x3 (0 ditampilkan sebagai '_')."""
    rows = []
    for r in range(BOARD_SIZE):
        cells = state[r * BOARD_SIZE:(r + 1) * BOARD_SIZE]
        rows.append(" ".join("_" if c == 0 else str(c) for c in cells))
    return "\n".join(rows)


# ---------------------------------------------------------------------------
# Pengujian empiris
# ---------------------------------------------------------------------------
def run_experiment(name, start, goal=GOAL_STATE):
    """Jalankan BFS untuk satu kasus dan ukur waktu serta memori puncak."""
    tracemalloc.start()
    t0 = time.perf_counter()
    result = bfs(start, goal)
    elapsed = time.perf_counter() - t0
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    return {
        "kasus": name,
        "state_awal": "".join(str(x) for x in start),
        "solvable": "Ya" if is_solvable(start, goal) else "Tidak",
        "status": "Solved" if result["solved"] else "Unsolvable",
        "langkah": result["steps"] if result["steps"] is not None else "-",
        "state_diperiksa": result["states_examined"],
        "state_dibangkitkan": result["states_generated"],
        "max_frontier": result["max_frontier"],
        "waktu_ms": round(elapsed * 1000, 3),
        "memori_puncak_kb": round(peak / 1024, 2),
        "solusi": " ".join(result["actions"]) if result["solved"] else "-",
        "_result": result,
    }


CSV_FIELDS = [
    "kasus", "state_awal", "solvable", "status", "langkah",
    "state_diperiksa", "state_dibangkitkan", "max_frontier",
    "waktu_ms", "memori_puncak_kb", "solusi",
]

TABLE_FIELDS = [
    ("kasus", "Kasus"), ("state_awal", "State Awal"), ("status", "Status"),
    ("langkah", "Langkah"), ("state_diperiksa", "State Diperiksa"),
    ("max_frontier", "Max Frontier"), ("waktu_ms", "Waktu (ms)"),
    ("memori_puncak_kb", "Memori (KB)"),
]


def format_table(rows):
    """Buat tabel teks rata kolom dari hasil eksperimen."""
    widths = []
    for key, header in TABLE_FIELDS:
        w = max([len(header)] + [len(str(r[key])) for r in rows])
        widths.append(w)
    sep = "+-" + "-+-".join("-" * w for w in widths) + "-+"
    head = "| " + " | ".join(h.ljust(w) for (_, h), w in zip(TABLE_FIELDS, widths)) + " |"
    lines = [sep, head, sep]
    for r in rows:
        lines.append("| " + " | ".join(
            str(r[k]).rjust(w) if isinstance(r[k], (int, float)) else str(r[k]).ljust(w)
            for (k, _), w in zip(TABLE_FIELDS, widths)) + " |")
    lines.append(sep)
    return "\n".join(lines)


def write_csv(rows, path=CSV_PATH):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=CSV_FIELDS, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def write_log(rows, table, path=LOG_PATH, started=None, finished=None):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write("LOG EKSEKUSI - Analysis of BFS for the 8-Puzzle Problem\n")
        f.write("=" * 60 + "\n")
        f.write(f"Mulai          : {started}\n")
        f.write(f"Selesai        : {finished}\n")
        f.write(f"Python         : {sys.version.split()[0]} ({platform.python_implementation()})\n")
        f.write(f"Platform       : {platform.platform()}\n")
        f.write(f"Goal state     : {GOAL_STATE}\n")
        f.write(f"Jumlah kasus   : {len(rows)}\n")
        f.write("Pengukuran     : waktu=time.perf_counter, memori=tracemalloc (puncak)\n\n")

        for r in rows:
            res = r["_result"]
            f.write("-" * 60 + "\n")
            f.write(f"[{r['kasus']}] state awal = {r['state_awal']}\n")
            f.write(format_board(tuple(int(c) for c in r["state_awal"])) + "\n")
            f.write(f"Solvable        : {r['solvable']}\n")
            f.write(f"Status          : {r['status']}\n")
            f.write(f"Langkah         : {r['langkah']}\n")
            f.write(f"State diperiksa : {r['state_diperiksa']}\n")
            f.write(f"State dibangkit : {r['state_dibangkitkan']}\n")
            f.write(f"Max frontier    : {r['max_frontier']}\n")
            f.write(f"Waktu           : {r['waktu_ms']} ms\n")
            f.write(f"Memori puncak   : {r['memori_puncak_kb']} KB\n")
            f.write(f"Solusi          : {r['solusi']}\n")
            if res["solved"] and 0 < res["steps"] <= 5:
                f.write("Jejak papan:\n")
                for i, s in enumerate(res["path"]):
                    label = "awal" if i == 0 else res["actions"][i - 1]
                    f.write(f"  ({i}) {label}\n")
                    for line in format_board(s).splitlines():
                        f.write("      " + line + "\n")
        f.write("-" * 60 + "\n\nRINGKASAN\n")
        f.write(table + "\n")


def main():
    started = datetime.now().isoformat(timespec="seconds")
    print("Analysis of BFS for the 8-Puzzle Problem")
    print(f"Goal state: {GOAL_STATE}\n")

    rows = []
    for name, state in TEST_CASES:
        print(f"Menjalankan {name} {state} ...", flush=True)
        rows.append(run_experiment(name, state))

    finished = datetime.now().isoformat(timespec="seconds")
    table = format_table(rows)
    write_csv(rows)
    write_log(rows, table, started=started, finished=finished)

    print("\nHASIL PENGUJIAN EMPIRIS BFS")
    print(table)
    print(f"\nCSV : {CSV_PATH}")
    print(f"Log : {LOG_PATH}")


if __name__ == "__main__":
    main()
