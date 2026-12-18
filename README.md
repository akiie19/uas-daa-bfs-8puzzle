# Analysis of BFS for the 8-Puzzle Problem

UAS Desain dan Analisis Algoritma. Isinya implementasi Breadth-First Search (BFS) murni berbasis Python CLI untuk 8-Puzzle, plus pengujian empiris (waktu, langkah, state diperiksa, memori). Spesifikasi lengkap ada di [PRD.md](PRD.md).

- Penanggung jawab teknis: Abdul Malik Hakim
- Hanya memakai Python standard library (tidak perlu `pip install`)

## Struktur

```
uas-daa-bfs-8puzzle/
├── PRD.md
├── bfs_8puzzle.py          # implementasi BFS + runner pengujian empiris
├── test_bfs_8puzzle.py     # unit test (unittest)
└── output/
    ├── hasil_pengujian_bfs.csv   # data mentah untuk tabel/grafik laporan
    └── log_eksekusi.txt          # log detail tiap kasus
```

## Cara menjalankan

```bash
python -m unittest -v                     # jalankan unit test
python bfs_8puzzle.py                     # jalankan pengujian, tulis ulang folder output/
python bfs_8puzzle.py --demo 123405678    # demo: tampilkan solusi langkah demi langkah
python bfs_8puzzle.py --interaktif        # demo: ketik initial state sendiri
```

Mode `--demo` dan `--interaktif` dipakai untuk demonstrasi saat presentasi dan tidak mengubah folder `output/`.

## Metode pengukuran

| Metrik | Cara ukur |
|---|---|
| Langkah | Panjang solusi BFS (selalu optimal) |
| State diperiksa | Jumlah state yang dikeluarkan dari antrian |
| State dibangkitkan | Jumlah state unik yang pernah masuk visited |
| Max frontier | Ukuran antrian terbesar selama pencarian |
| Waktu | `time.perf_counter`, median dari 5 kali run, tanpa `tracemalloc` |
| Memori | Puncak alokasi `tracemalloc`, diukur di run terpisah |

Kasus yang tidak bisa diselesaikan dideteksi lewat paritas inversi sebelum BFS dijalankan.

## Kolom CSV

`kasus, state_awal, solvable, status, langkah, state_diperiksa, state_dibangkitkan, max_frontier, waktu_ms, waktu_min_ms, waktu_max_ms, ulangan, memori_puncak_kb, solusi`

`state_awal` ditulis sebagai 9 digit dibaca per baris (`0` = kotak kosong). `solusi` berisi urutan gerakan kotak kosong (`UP/DOWN/LEFT/RIGHT`).

Angka waktu dan memori tergantung mesin. Hasil di folder `output/` dibuat di VM Linux, Python 3.12.
