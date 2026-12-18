# Analysis of BFS for the 8-Puzzle Problem

Repositori proyek UAS mata kuliah **Desain dan Analisis Algoritma (DAA)** untuk penyelesaian dan evaluasi empiris algoritma **Breadth-First Search (BFS)** pada permainan **8-Puzzle** menggunakan bahasa pemrograman Python.

## Anggota Kelompok
1. **Abdul Malik Hakim** (Koordinator)
2. **Adelia Ningsih**
3. **Harshanda Milani Amaliyah**
4. **Rafly Septian Ramadahan**
5. **Ridho Alfikri**

## Gambaran Program
Program mengimplementasikan algoritma BFS secara mandiri menggunakan Python Standard Library (tanpa library eksternal maupun solver siap pakai):
- **Representasi papan:** `tuple` 1 dimensi berisi 9 angka unik `0`–`8` (`0` = kotak kosong), dengan *goal state* `(1, 2, 3, 4, 5, 6, 7, 8, 0)`.
- **Komponen BFS:** validasi input, pemeriksaan *solvability* (paritas jumlah inversi), pencarian posisi kotak kosong, pembangkitan gerakan valid (`UP`, `DOWN`, `LEFT`, `RIGHT`), antrian FIFO (`collections.deque`), pencatatan *visited* beserta *parent*, serta rekonstruksi jalur solusi.
- **Pengujian empiris:** mengukur langkah solusi, jumlah *state* yang diperiksa, waktu eksekusi (median 5 kali pengulangan menggunakan `time.perf_counter`), dan puncak alokasi memori (`tracemalloc`) pada 11 konfigurasi uji (`K01`–`K11`).

## Struktur Direktori
```text
uas-daa-bfs-8puzzle/
├── README.md
├── bfs_8puzzle.py          # Program utama BFS, pengujian empiris, dan mode demo
├── test_bfs_8puzzle.py     # Pengujian unit (unittest)
└── output/
    ├── hasil_pengujian_bfs.csv   # Data hasil pengujian terstruktur (CSV)
    └── log_eksekusi.txt          # Catatan lingkungan, rincian per kasus, dan ringkasan
```

## Cara Menjalankan
Pastikan Python 3 sudah terpasang, lalu jalankan dari direktori proyek:

1. **Menjalankan pengujian empiris seluruh kasus (`K01`–`K11`):**
   ```bash
   python bfs_8puzzle.py
   ```
   Perintah ini menampilkan tabel hasil di terminal serta memperbarui file di folder `output/`.

2. **Demonstrasi penyelesaian satu *initial state* langkah demi langkah:**
   ```bash
   python bfs_8puzzle.py --demo 123046758
   ```
   Contoh kasus tidak *solvable*:
   ```bash
   python bfs_8puzzle.py --demo 123456870
   ```

3. **Menjalankan *unit test*:**
   ```bash
   python -m unittest -v
   ```
