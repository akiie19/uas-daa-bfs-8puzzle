"""
Analysis of BFS for the 8-Puzzle Problem (UAS Desain dan Analisis Algoritma).

Implementasi Breadth-First Search (BFS) untuk 8-Puzzle beserta pengujian
empiris: waktu eksekusi, langkah solusi, state diperiksa, dan memori.
Hanya menggunakan Python standard library.

Representasi state: tuple 9 integer unik 0..8, dengan 0 = kotak kosong.

Penggunaan:
    python bfs_8puzzle.py                    # pengujian empiris semua kasus
    python bfs_8puzzle.py --demo 123046758   # demonstrasi satu initial state
Pengujian empiris menghasilkan:
    output/hasil_pengujian_bfs.csv
    output/log_eksekusi.txt
"""

import argparse
import csv
import os
import platform
import statistics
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

# Konfigurasi pengujian (nama kasus, initial state).
# Diurutkan dari yang dekat dengan goal sampai yang paling jauh (31 langkah,
# jarak maksimum 8-puzzle), ditambah satu kasus tidak solvable.
TEST_CASES = [
    ("K01", (1, 2, 3, 4, 5, 6, 7, 8, 0)),
    ("K02", (1, 2, 3, 4, 5, 6, 7, 0, 8)),
    ("K03", (1, 2, 3, 0, 4, 6, 7, 5, 8)),
    ("K04", (4, 1, 3, 7, 2, 6, 0, 5, 8)),
    ("K05", (1, 6, 2, 5, 7, 3, 0, 4, 8)),
    ("K06", (8, 1, 3, 4, 0, 2, 7, 6, 5)),
    ("K07", (3, 1, 6, 7, 4, 5, 0, 2, 8)),
    ("K08", (3, 8, 7, 5, 1, 2, 4, 6, 0)),
    ("K09", (5, 1, 8, 6, 7, 3, 0, 2, 4)),
    ("K10", (8, 6, 7, 2, 5, 4, 3, 0, 1)),
    ("K11", (1, 2, 3, 4, 5, 6, 8, 7, 0)),
]

# Pengukuran waktu diulang dengan prosedur yang sama; yang dilaporkan median.
TIMING_REPEATS = 5


# ---------------------------------------------------------------------------
# Komponen BFS 8-Puzzle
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
    """Hitung jumlah pasangan ubin yang urutannya terbalik (kotak kosong diabaikan)."""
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


def find_blank(state):
    """Kembalikan (baris, kolom) posisi kotak kosong (0)."""
    return divmod(state.index(0), BOARD_SIZE)


def get_neighbors(state):
    """Kembalikan list (aksi, state_baru) dari semua gerakan valid kotak kosong."""
    neighbors = []
    row, col = find_blank(state)
    zero = row * BOARD_SIZE + col
    for action, dr, dc in MOVES:
        nr, nc = row + dr, col + dc
        if 0 <= nr < BOARD_SIZE and 0 <= nc < BOARD_SIZE:
            target = nr * BOARD_SIZE + nc
            new_state = list(state)
            new_state[zero], new_state[target] = new_state[target], new_state[zero]
            neighbors.append((action, tuple(new_state)))
    return neighbors


def reconstruct_path(parents, goal):
    """Bangun ulang urutan aksi dan state dari initial state ke goal."""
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
    BFS dari start ke goal.

    Mengembalikan dict:
        solved          : True jika goal ditemukan
        actions         : urutan gerak kotak kosong (UP/DOWN/LEFT/RIGHT)
        path            : urutan state dari start sampai goal
        steps           : jumlah langkah solusi (None jika tidak solvable)
        states_examined : jumlah state yang diambil dari Queue dan diperiksa
    """
    validate_state(start)
    validate_state(goal)

    result = {"solved": False, "actions": [], "path": [], "steps": None, "states_examined": 0}

    # Kasus tidak solvable dikenali lebih dulu sehingga BFS tidak perlu
    # menjelajahi seluruh 9!/2 state hanya untuk menyimpulkan tidak ada solusi.
    if not is_solvable(start, goal):
        return result

    queue = deque([start])          # Queue FIFO
    parents = {start: None}         # visited + parent/gerak untuk rekonstruksi jalur

    while queue:
        state = queue.popleft()
        result["states_examined"] += 1

        if state == goal:
            actions, path = reconstruct_path(parents, state)
            result.update(solved=True, actions=actions, path=path, steps=len(actions))
            return result

        for action, nxt in get_neighbors(state):
            if nxt not in parents:
                parents[nxt] = (state, action)
                queue.append(nxt)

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
def run_experiment(name, start, goal=GOAL_STATE, repeats=TIMING_REPEATS):
    """
    Jalankan BFS untuk satu kasus.

    - Waktu diukur tanpa tracemalloc (tracemalloc memperlambat eksekusi),
      diulang `repeats` kali, dan yang dilaporkan adalah median.
    - Memori puncak diukur pada run terpisah dengan tracemalloc.
    """
    repeats = max(1, int(repeats))
    times = []
    result = None
    for _ in range(repeats):
        t0 = time.perf_counter()
        result = bfs(start, goal)
        times.append(time.perf_counter() - t0)

    tracemalloc.start()
    bfs(start, goal)
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    return {
        "kasus": name,
        "initial_state": "".join(str(x) for x in start),
        "solusi_ditemukan": "Ya" if result["solved"] else "Tidak",
        "langkah_solusi": result["steps"] if result["steps"] is not None else "-",
        "state_diperiksa": result["states_examined"],
        "waktu_ms": round(statistics.median(times) * 1000, 3),
        "memori_kb": round(peak / 1024, 2),
        "_times_ms": [round(t * 1000, 3) for t in times],
        "_result": result,
    }


CSV_FIELDS = [
    "kasus", "initial_state", "solusi_ditemukan", "langkah_solusi",
    "state_diperiksa", "waktu_ms", "memori_kb",
]

TABLE_HEADERS = {
    "kasus": "Kasus",
    "initial_state": "Initial State",
    "solusi_ditemukan": "Solusi?",
    "langkah_solusi": "Langkah Solusi",
    "state_diperiksa": "State Diperiksa",
    "waktu_ms": "Waktu (ms)",
    "memori_kb": "Memori (KB)",
}


def format_table(rows):
    """Buat tabel teks rata kolom dari hasil eksperimen."""
    widths = [max([len(TABLE_HEADERS[k])] + [len(str(r[k])) for r in rows]) for k in CSV_FIELDS]
    sep = "+-" + "-+-".join("-" * w for w in widths) + "-+"
    head = "| " + " | ".join(TABLE_HEADERS[k].ljust(w) for k, w in zip(CSV_FIELDS, widths)) + " |"
    lines = [sep, head, sep]
    for r in rows:
        lines.append("| " + " | ".join(
            str(r[k]).rjust(w) if isinstance(r[k], (int, float)) else str(r[k]).ljust(w)
            for k, w in zip(CSV_FIELDS, widths)) + " |")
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
        f.write(f"Mulai      : {started}\n")
        f.write(f"Selesai    : {finished}\n")
        f.write(f"Python     : {sys.version.split()[0]} ({platform.python_implementation()})\n")
        f.write(f"Platform   : {platform.platform()}\n")
        f.write(f"Prosesor   : {platform.processor() or platform.machine()}, "
                f"{os.cpu_count()} core logis\n")
        f.write(f"Goal state : {''.join(str(x) for x in GOAL_STATE)}\n")
        f.write("Perintah   : python bfs_8puzzle.py\n\n")

        f.write("METODE PENGUKURAN\n"
                f"  - Waktu  : time.perf_counter, diulang {TIMING_REPEATS}x, dilaporkan median (ms).\n"
                "  - Memori : puncak alokasi tracemalloc pada run terpisah (KB).\n"
                "  - Langkah solusi dan state diperiksa dihitung langsung oleh BFS.\n\n")

        f.write("KETERBATASAN PENGUKURAN\n"
                "  - Memori tracemalloc hanya mencakup objek Python yang dialokasikan\n"
                "    selama BFS, bukan total RAM proses.\n"
                "  - Waktu bergantung pada mesin dan beban sistem saat pengujian.\n"
                "  - Kasus tidak solvable dikenali lewat paritas inversi sebelum BFS,\n"
                "    sehingga state diperiksa = 0.\n\n")

        f.write("KONFIGURASI DAN HASIL PER KASUS\n")
        for r in rows:
            res = r["_result"]
            start = tuple(int(c) for c in r["initial_state"])
            f.write("-" * 60 + "\n")
            f.write(f"[{r['kasus']}] initial state = {r['initial_state']}\n")
            f.write(format_board(start) + "\n")
            f.write(f"Jumlah inversi  : {count_inversions(start)} "
                    f"({'solvable' if is_solvable(start) else 'tidak solvable'})\n")
            f.write(f"Solusi?         : {r['solusi_ditemukan']}\n")
            f.write(f"Langkah solusi  : {r['langkah_solusi']}\n")
            f.write(f"State diperiksa : {r['state_diperiksa']}\n")
            f.write(f"Waktu (median)  : {r['waktu_ms']} ms; tiap ulangan: {r['_times_ms']}\n")
            f.write(f"Memori puncak   : {r['memori_kb']} KB\n")
            if not res["solved"]:
                urutan = "-"
            elif not res["actions"]:
                urutan = "(tidak ada, initial state sudah sama dengan goal)"
            else:
                urutan = " ".join(res["actions"])
            f.write(f"Urutan langkah  : {urutan}\n")
        f.write("-" * 60 + "\n\nRINGKASAN\n")
        f.write(table + "\n")


def run_benchmark():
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


# ---------------------------------------------------------------------------
# Demonstrasi program
# ---------------------------------------------------------------------------
def parse_state(text):
    """Ubah teks '123046758' atau '1,2,3,0,4,6,7,5,8' menjadi state."""
    cleaned = text.replace(",", " ").split()
    if len(cleaned) == 1:
        cleaned = list(cleaned[0])
    try:
        state = tuple(int(x) for x in cleaned)
    except ValueError:
        raise ValueError("State hanya boleh berisi angka 0-8.")
    validate_state(state)
    return state


def demo(start, goal=GOAL_STATE):
    """Selesaikan satu initial state dan tampilkan solusi langkah demi langkah."""
    print("Initial state:")
    print(format_board(start))
    print("\nGoal state:")
    print(format_board(goal))

    t0 = time.perf_counter()
    result = bfs(start, goal)
    elapsed = (time.perf_counter() - t0) * 1000

    if not result["solved"]:
        print(f"\nTidak solvable (inversi initial={count_inversions(start)}, "
              f"goal={count_inversions(goal)}; paritas berbeda). Goal tidak dapat dicapai.")
        return result

    print(f"\nSolusi ditemukan: {result['steps']} langkah")
    for i, s in enumerate(result["path"][1:], start=1):
        print(f"\nLangkah {i}: kotak kosong {result['actions'][i - 1]}")
        print(format_board(s))

    urutan = " ".join(result["actions"]) if result["actions"] else "(tidak ada, initial state sudah sama dengan goal)"
    print(f"\nUrutan langkah  : {urutan}")
    print(f"State diperiksa : {result['states_examined']}")
    print(f"Waktu           : {elapsed:.3f} ms")
    return result


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="BFS untuk 8-Puzzle. Tanpa argumen: jalankan pengujian empiris.")
    parser.add_argument("--demo", metavar="STATE",
                        help="selesaikan satu initial state, contoh: --demo 123046758")
    args = parser.parse_args(argv)

    try:
        if args.demo:
            demo(parse_state(args.demo))
        else:
            run_benchmark()
    except ValueError as e:
        print(f"Input tidak valid: {e}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
