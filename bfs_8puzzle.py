# Program BFS untuk 8-Puzzle (Proyek UAS Desain dan Analisis Algoritma)
# Penggunaan:
#   python bfs_8puzzle.py                  -> jalankan semua kasus uji, simpan CSV/log/grafik ke output/
#   python bfs_8puzzle.py --demo 123046758 -> tampilkan langkah penyelesaian satu kasus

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

# Perubahan (baris, kolom) mengikuti arah gerak kotak kosong (0).
MOVES = (
    ("UP", -1, 0),
    ("DOWN", 1, 0),
    ("LEFT", 0, -1),
    ("RIGHT", 0, 1),
)

# K01-K10 solvable (kedalaman solusi 0 sampai 31 langkah), K11 tidak solvable.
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

TIMING_REPEATS = 5


def validate_state(state):
    if not isinstance(state, tuple):
        raise ValueError("State harus berupa tuple.")
    if len(state) != BOARD_SIZE * BOARD_SIZE:
        raise ValueError("State harus berisi tepat 9 elemen.")
    # bool merupakan subclass dari int di Python sehingga perlu ditolak eksplisit.
    if not all(isinstance(x, int) and not isinstance(x, bool) for x in state):
        raise ValueError("Semua elemen state harus integer.")
    if sorted(state) != list(range(9)):
        raise ValueError("State harus berisi integer unik 0 sampai 8.")
    return True


def count_inversions(state):
    # Kotak kosong (0) diabaikan karena bukan ubin bernomor.
    tiles = [x for x in state if x != 0]
    inv = 0
    for i in range(len(tiles)):
        for j in range(i + 1, len(tiles)):
            if tiles[i] > tiles[j]:
                inv += 1
    return inv


def is_solvable(state, goal=GOAL_STATE):
    # Pada papan berlebar ganjil (3x3), gerak sah tidak pernah mengubah paritas inversi.
    return count_inversions(state) % 2 == count_inversions(goal) % 2


def find_blank(state):
    return divmod(state.index(0), BOARD_SIZE)


def get_neighbors(state):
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
    validate_state(start)
    validate_state(goal)

    result = {
        "solved": False,
        "actions": [],
        "path": [],
        "steps": None,
        "states_examined": 0,
        "states_discovered": 0,
        "max_queue_size": 0,
    }

    if not is_solvable(start, goal):
        return result

    queue = deque([start])
    # Satu dictionary dipakai sekaligus sebagai penanda visited O(1) dan penyimpan parent.
    parents = {start: None}
    max_queue = 1

    while queue:
        state = queue.popleft()
        result["states_examined"] += 1

        if state == goal:
            actions, path = reconstruct_path(parents, state)
            result.update(
                solved=True,
                actions=actions,
                path=path,
                steps=len(actions),
                states_discovered=len(parents),
                max_queue_size=max_queue,
            )
            return result

        for action, nxt in get_neighbors(state):
            if nxt not in parents:
                parents[nxt] = (state, action)
                queue.append(nxt)
        if len(queue) > max_queue:
            max_queue = len(queue)

    result.update(states_discovered=len(parents), max_queue_size=max_queue)
    return result


def format_board(state):
    rows = []
    for r in range(BOARD_SIZE):
        cells = state[r * BOARD_SIZE:(r + 1) * BOARD_SIZE]
        rows.append(" ".join("_" if c == 0 else str(c) for c in cells))
    return "\n".join(rows)


def run_experiment(name, start, goal=GOAL_STATE, repeats=TIMING_REPEATS):
    repeats = max(1, int(repeats))
    times = []
    result = None
    for _ in range(repeats):
        t0 = time.perf_counter()
        result = bfs(start, goal)
        times.append(time.perf_counter() - t0)

    # Ukur memori pada eksekusi terpisah agar overhead tracemalloc tidak memengaruhi waktu.
    tracemalloc.start()
    bfs(start, goal)
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    return {
        "kasus": name,
        "initial_state": "".join(str(x) for x in start),
        "inversi": count_inversions(start),
        "solusi_ditemukan": "Ya" if result["solved"] else "Tidak",
        "langkah_solusi": result["steps"] if result["steps"] is not None else "-",
        "state_diperiksa": result["states_examined"],
        "state_ditemukan": result["states_discovered"],
        "queue_puncak": result["max_queue_size"],
        "waktu_ms": round(statistics.median(times) * 1000, 3),
        "memori_kb": round(peak / 1024, 2),
        "_times_ms": [round(t * 1000, 3) for t in times],
        "_result": result,
    }


CSV_FIELDS = [
    "kasus",
    "initial_state",
    "inversi",
    "solusi_ditemukan",
    "langkah_solusi",
    "state_diperiksa",
    "state_ditemukan",
    "queue_puncak",
    "waktu_ms",
    "memori_kb",
]

TABLE_HEADERS = {
    "kasus": "Kasus",
    "initial_state": "Initial State",
    "inversi": "Inversi",
    "solusi_ditemukan": "Solusi?",
    "langkah_solusi": "Langkah",
    "state_diperiksa": "State Diperiksa",
    "state_ditemukan": "State Ditemukan",
    "queue_puncak": "Queue Puncak",
    "waktu_ms": "Waktu (ms)",
    "memori_kb": "Memori (KB)",
}


def format_table(rows):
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
        f.write("LOG EKSEKUSI: Analysis of BFS for the 8-Puzzle Problem\n")
        f.write("=" * 72 + "\n")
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
                "  - Memori : puncak alokasi tracemalloc pada eksekusi terpisah (KB).\n"
                "  - Langkah solusi, state diperiksa, state ditemukan, dan queue puncak\n"
                "    dihitung langsung selama penelusuran BFS.\n\n")

        f.write("KETERBATASAN PENGUKURAN\n"
                "  - Memori tracemalloc hanya mencakup objek Python yang dialokasikan\n"
                "    selama BFS berjalan, bukan total RAM proses sistem operasi.\n"
                "  - Waktu eksekusi bergantung pada perangkat keras dan beban sistem.\n"
                "  - Kasus tidak solvable dihentikan melalui uji paritas inversi sebelum\n"
                "    penelusuran queue dimulai, sehingga state diperiksa = 0.\n\n")

        f.write("KONFIGURASI DAN HASIL PER KASUS\n")
        for r in rows:
            res = r["_result"]
            start = tuple(int(c) for c in r["initial_state"])
            f.write("-" * 72 + "\n")
            f.write(f"[{r['kasus']}] initial state = {r['initial_state']}\n")
            f.write(format_board(start) + "\n")
            f.write(f"Jumlah inversi  : {r['inversi']} "
                    f"({'solvable' if is_solvable(start) else 'tidak solvable'})\n")
            f.write(f"Solusi?         : {r['solusi_ditemukan']}\n")
            f.write(f"Langkah solusi  : {r['langkah_solusi']}\n")
            f.write(f"State diperiksa : {r['state_diperiksa']}\n")
            f.write(f"State ditemukan : {r['state_ditemukan']}\n")
            f.write(f"Queue puncak    : {r['queue_puncak']}\n")
            f.write(f"Waktu (median)  : {r['waktu_ms']} ms; tiap ulangan: {r['_times_ms']}\n")
            f.write(f"Memori puncak   : {r['memori_kb']} KB\n")
            if not res["solved"]:
                urutan = "-"
            elif not res["actions"]:
                urutan = "(tidak ada, initial state sudah sama dengan goal)"
            else:
                urutan = " ".join(res["actions"])
            f.write(f"Urutan langkah  : {urutan}\n")
        f.write("-" * 72 + "\n\nRINGKASAN\n")
        f.write(table + "\n")


def write_charts(rows, out_dir=OUTPUT_DIR):
    # Impor opsional agar solver BFS tetap berjalan di lingkungan tanpa matplotlib.
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        import matplotlib.ticker as ticker
    except ImportError:
        return []

    os.makedirs(out_dir, exist_ok=True)
    solvable = [r for r in rows if r["solusi_ditemukan"] == "Ya"]
    if not solvable:
        return []

    navy, rust, slate, grid_c = "#1B365D", "#B84A27", "#5C6773", "#D9DEE3"
    steps = [int(r["langkah_solusi"]) for r in solvable]
    examined = [int(r["state_diperiksa"]) for r in solvable]
    discovered = [int(r["state_ditemukan"]) for r in solvable]
    peak_q = [int(r["queue_puncak"]) for r in solvable]
    times = [float(r["waktu_ms"]) for r in solvable]
    mem_kb = [float(r["memori_kb"]) for r in solvable]
    mem_mb = [m / 1024.0 for m in mem_kb]

    def style_ax(ax):
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.spines["left"].set_color("#333333")
        ax.spines["bottom"].set_color("#333333")
        ax.grid(True, linestyle="--", linewidth=0.6, color=grid_c, alpha=0.9)
        ax.set_axisbelow(True)

    saved = []

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.6), dpi=220)
    fig.patch.set_facecolor("white")
    style_ax(ax1)
    ax1.axhline(181440, color=slate, linestyle=":", linewidth=1.2, label="Batas ruang solvable (181.440)")
    ax1.plot(steps, discovered, marker="o", linewidth=2.0, markersize=5.5, color=navy, label="State ditemukan (visited)")
    ax1.plot(steps, examined, marker="s", linewidth=1.7, markersize=4.8, linestyle="--", color="#3B6E8C", label="State diperiksa (dequeue)")
    ax1.plot(steps, peak_q, marker="^", linewidth=1.8, markersize=5.2, color=rust, label="Queue puncak (frontier)")
    ax1.set_title("A. Skala Linear: Lonjakan & Saturasi Ruang State", fontsize=10.5, fontweight="bold", pad=10, color="#111111")
    ax1.set_xlabel("Kedalaman solusi optimal d (langkah)", fontsize=9.5)
    ax1.set_ylabel("Jumlah state", fontsize=9.5)
    ax1.yaxis.set_major_formatter(ticker.FuncFormatter(lambda x, _: f"{int(x):,}".replace(",", ".")))
    ax1.set_xticks(steps)
    ax1.legend(frameon=True, facecolor="white", edgecolor=grid_c, fontsize=8.2, loc="upper left")

    style_ax(ax2)
    ax2.plot(steps, discovered, marker="o", linewidth=2.0, markersize=5.5, color=navy, label="State ditemukan (visited)")
    ax2.plot(steps, peak_q, marker="^", linewidth=1.8, markersize=5.2, color=rust, label="Queue puncak (frontier)")
    ax2.set_yscale("log")
    ax2.set_title("B. Skala Logaritmik: Laju Eksponensial per Kedalaman", fontsize=10.5, fontweight="bold", pad=10, color="#111111")
    ax2.set_xlabel("Kedalaman solusi optimal d (langkah)", fontsize=9.5)
    ax2.set_ylabel("Jumlah state (skala log10)", fontsize=9.5)
    ax2.set_xticks(steps)
    for r in solvable:
        d = int(r["langkah_solusi"])
        if d in (0, 6, 14, 22, 31):
            ax2.annotate(r["kasus"], (d, int(r["state_ditemukan"])), textcoords="offset points",
                         xytext=(0, 7), ha="center", fontsize=8, color="#111111", fontweight="bold")
    ax2.legend(frameon=True, facecolor="white", edgecolor=grid_c, fontsize=8.2, loc="lower right")
    fig.tight_layout(pad=1.6)
    p1 = os.path.join(out_dir, "grafik_state_vs_langkah.png")
    fig.savefig(p1, dpi=220, facecolor="white")
    plt.close(fig)
    saved.append(p1)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.6), dpi=220)
    fig.patch.set_facecolor("white")
    style_ax(ax1)
    ax1.plot(steps, times, marker="o", linewidth=2.1, markersize=5.8, color=navy)
    ax1.fill_between(steps, times, color=navy, alpha=0.08)
    ax1.set_title("A. Waktu Eksekusi Median terhadap Kedalaman Solusi", fontsize=10.5, fontweight="bold", pad=10, color="#111111")
    ax1.set_xlabel("Kedalaman solusi optimal d (langkah)", fontsize=9.5)
    ax1.set_ylabel("Waktu eksekusi median (ms)", fontsize=9.5)
    ax1.set_xticks(steps)
    ax1.set_ylim(-10, max(times) * 1.14)
    for r in solvable:
        d = int(r["langkah_solusi"])
        w = float(r["waktu_ms"])
        if d in (10, 18, 22, 26, 31):
            offset = (-8, 8) if d == 26 else (0, 7)
            ax1.annotate(f"{w:.1f} ms", (d, w), textcoords="offset points",
                         xytext=offset, ha="center", fontsize=7.8, color="#111111")

    style_ax(ax2)
    labels = [f"{r['kasus']}\n(d={r['langkah_solusi']})" for r in solvable]
    bars = ax2.bar(range(len(solvable)), mem_mb, color=rust, width=0.62, edgecolor="#8A351B")
    ax2.set_title("B. Puncak Alokasi Memori tracemalloc per Kasus Solvable", fontsize=10.5, fontweight="bold", pad=10, color="#111111")
    ax2.set_xlabel("Kasus uji dan kedalaman solusi", fontsize=9.5)
    ax2.set_ylabel("Memori puncak (MB)", fontsize=9.5)
    ax2.set_xticks(range(len(solvable)))
    ax2.set_xticklabels(labels, fontsize=7.8)
    for bar, val_mb, kb in zip(bars, mem_mb, mem_kb):
        txt = f"{val_mb:.1f}" if val_mb >= 1.0 else (f"{kb:.0f} KB" if kb >= 5 else f"{kb:.1f} KB")
        ax2.annotate(txt, (bar.get_x() + bar.get_width() / 2, bar.get_height()),
                     textcoords="offset points", xytext=(0, 4), ha="center", fontsize=7.3, color="#111111")
    ax2.set_ylim(0, max(mem_mb) * 1.16)
    fig.tight_layout(pad=1.6)
    p2 = os.path.join(out_dir, "grafik_waktu_dan_memori.png")
    fig.savefig(p2, dpi=220, facecolor="white")
    plt.close(fig)
    saved.append(p2)

    k03_res = bfs((1, 2, 3, 0, 4, 6, 7, 5, 8))
    states = k03_res["path"]
    titles = ["Initial State\n(K03: 123046758)"] + [
        f"Langkah {i}: {act}" for i, act in enumerate(k03_res["actions"], start=1)
    ]
    fig, axes = plt.subplots(1, len(states), figsize=(10.2, 2.9), dpi=220)
    fig.patch.set_facecolor("white")
    for idx, (ax, st, title) in enumerate(zip(axes, states, titles)):
        ax.set_xlim(0, 3)
        ax.set_ylim(0, 3)
        ax.set_aspect("equal")
        ax.axis("off")
        ax.set_title(title, fontsize=9.5, fontweight="bold", pad=8, color="#111111")
        prev_zero = states[idx - 1].index(0) if idx > 0 else None
        for pos, val in enumerate(st):
            r_idx, c_idx = divmod(pos, 3)
            y = 2 - r_idx
            if val == 0:
                face, edge, label = "#EEF2F6", "#9AA5B1", ""
            elif prev_zero is not None and pos == prev_zero:
                face, edge, label = "#FDE8E1", rust, str(val)
            else:
                face, edge, label = "#FFFFFF", navy, str(val)
            ax.add_patch(plt.Rectangle((c_idx + 0.05, y + 0.05), 0.9, 0.9,
                                       facecolor=face, edgecolor=edge, linewidth=1.8))
            if label:
                ax.text(c_idx + 0.5, y + 0.5, label, ha="center", va="center",
                        fontsize=14, fontweight="bold", color="#111111")
    fig.tight_layout(pad=1.2)
    p3 = os.path.join(out_dir, "grafik_demo_k03.png")
    fig.savefig(p3, dpi=220, facecolor="white")
    plt.close(fig)
    saved.append(p3)

    return saved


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
    charts = write_charts(rows)

    print("\nHASIL PENGUJIAN EMPIRIS BFS")
    print(table)
    print(f"\nCSV : {CSV_PATH}")
    print(f"Log : {LOG_PATH}")
    for p in charts:
        print(f"PNG : {p}")
    return rows


def parse_state(text):
    cleaned = text.replace("_", "0").replace(",", " ").split()
    if len(cleaned) == 1:
        cleaned = list(cleaned[0])
    try:
        state = tuple(int(x) for x in cleaned)
    except ValueError:
        raise ValueError("State hanya boleh berisi angka 0-8 (atau _ untuk 0).")
    validate_state(state)
    return state


def demo(start, goal=GOAL_STATE):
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
    print(f"State ditemukan : {result['states_discovered']}")
    print(f"Queue puncak    : {result['max_queue_size']}")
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
