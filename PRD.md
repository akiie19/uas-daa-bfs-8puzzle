# PRD: Implementasi & Pengujian Empiris BFS untuk 8-Puzzle (UAS DAA)

## 1. Ringkasan & Lingkup Jobdesk
- **Proyek:** Analysis of BFS for the 8-Puzzle Problem (Mata Kuliah Desain dan Analisis Algoritma).
- **Penanggung Jawab Teknis:** Abdul Malik Hakim (Koordinator & Implementator Python).
- **Fokus Lingkup:** Hanya membangun program BFS murni berbasis Python CLI, mengeksekusi pengujian empiris terukur (waktu, langkah, state diperiksa, memori), serta mengekspor hasil mentah terstruktur untuk diolah menjadi tabel/grafik laporan oleh Ridho Alfikri dan dipelajari anggota kelompok lain.
- **Di Luar Lingkup:** Pembuatan GUI/web app, implementasi algoritma lain (DFS/A*), atau penulisan bab teori laporan.

## 2. Spesifikasi Masalah 8-Puzzle
- **Representasi State:** Tuple 1 dimensi berisi 9 integer unik `0` sampai `8`, di mana `0` merepresentasikan kotak kosong.
- **Goal State (Default):** `(1, 2, 3, 4, 5, 6, 7, 8, 0)` yang merepresentasikan papan:
  ```text
  1 2 3
  4 5 6
  7 8 0
  ```
- **Aturan Gerak:** Kotak kosong (`0`) hanya dapat bertukar posisi dengan ubin yang bersebelahan secara vertikal atau horizontal (`UP`, `DOWN`, `LEFT`, `RIGHT`) selama posisi tujuan masih berada di dalam papan `3 × 3`.
- **Validitas State:** Input wajib berupa `tuple` dengan panjang tepat 9 dan memuat seluruh bilangan bulat unik `0` sampai `8` (bukan `bool` atau tipe lain). Input yang melanggar aturan ini harus membangkitkan `ValueError`.
- **Kondisi Solvability:** Pada papan `3 × 3` (lebar ganjil), setiap gerakan legal mempertahankan paritas jumlah inversi (pasangan ubin `a > b` dengan `a, b != 0` yang kemunculannya mendahului `b`). Suatu `initial state` dapat mencapai `goal state` jika dan hanya jika `count_inversions(initial) % 2 == count_inversions(goal) % 2`.

## 3. Batasan Teknis & Struktur Proyek
- **Tanpa Library Eksternal:** Seluruh kode wajib memakai Python Standard Library saja (`collections.deque`, `time.perf_counter`, `tracemalloc`, `statistics`, `csv`, `argparse`, `os`, `sys`, `platform`, `datetime`, `unittest`). Dilarang menggunakan paket pihak ketiga maupun library solver siap pakai.
- **Struktur Direktori:**
  ```text
  uas-daa-bfs-8puzzle/
  ├── PRD.md
  ├── bfs_8puzzle.py
  ├── test_bfs_8puzzle.py
  └── output/
      ├── hasil_pengujian_bfs.csv
      └── log_eksekusi.txt
  ```

## 4. Spesifikasi Implementasi (`bfs_8puzzle.py`)
Program minimal wajib memuat seluruh komponen sesuai panduan pengerjaan UAS:
1. **Validasi & Pemeriksaan Solvability (`validate_state`, `count_inversions`, `is_solvable`):** Memastikan validitas susunan papan dan mendeteksi konfigurasi yang tidak dapat mencapai goal sebelum penelusuran penuh dijalankan.
2. **Pencarian Posisi Kosong (`find_blank`):** Mengembalikan koordinat `(baris, kolom)` dari elemen `0` pada state yang sedang diproses.
3. **Pembangkitan Tetangga (`get_neighbors`):** Menghasilkan daftar pasangan `(aksi, state_baru)` untuk seluruh gerakan valid kotak kosong sesuai urutan arah `UP`, `DOWN`, `LEFT`, `RIGHT`.
4. **Algoritma BFS (`bfs`):**
   - Menggunakan antrian FIFO (`collections.deque`) untuk menelusuri ruang pencarian per tingkat kedalaman sehingga menjamin solusi langkah minimum (optimal) dan lengkap (complete).
   - Menggunakan struktur `parents` (`dict`) yang sekaligus berfungsi sebagai himpunan `visited` (mencegah pemrosesan state berulang) dan penyimpan jejak `(state_sebelumnya, aksi)`.
   - Menghentikan pencarian saat state yang dikeluarkan dari antrian sama dengan `goal`, serta menghitung `states_examined` setiap kali satu state diambil dari antrian untuk diperiksa.
5. **Rekonstruksi Jalur (`reconstruct_path`):** Menelusuri balik `parents` dari `goal` ke `initial state` untuk menghasilkan urutan gerakan (`actions`) dan urutan konfigurasi papan (`path`).
6. **Mode Demonstrasi CLI (`--demo STATE`):** Menampilkan papan awal, papan tujuan, status solvability, langkah perpindahan papan secara berurutan, jumlah state diperiksa, dan waktu eksekusi untuk keperluan demonstrasi presentasi tanpa menimpa file di `output/`.

## 5. Spesifikasi Pengujian Empiris & Format Output
- **Konfigurasi Kasus Uji (`TEST_CASES`):** Memuat 11 konfigurasi terstandar tanpa label tingkat kesulitan subjektif:
  - `K01` s.d. `K10`: Konfigurasi solvable dengan jarak solusi optimal bertingkat (`0, 1, 3, 6, 10, 14, 18, 22, 26, 31` langkah; `31` adalah diameter maksimum ruang state 8-Puzzle yang memiliki `9! / 2 = 181.440` state terjangkau).
  - `K11`: Konfigurasi tidak solvable (`(1, 2, 3, 4, 5, 6, 8, 7, 0)`, 1 inversi) untuk menguji penanganan ketidaklayakan solusi.
- **Prosedur Pengukuran (`run_experiment`):**
  - **Waktu (`waktu_ms`):** Diukur memakai `time.perf_counter()` tanpa `tracemalloc` agar bebas overhead pelacakan memori, diulang `5` kali dengan prosedur identik, dan dilaporkan nilai **median** dalam milidetik (`ms`).
  - **Memori (`memori_kb`):** Diukur pada eksekusi terpisah memakai puncak alokasi `tracemalloc.get_traced_memory()` dalam kilobyte (`KB`).
- **Format `output/hasil_pengujian_bfs.csv`:**
  Mengikuti kolom tabel hasil pada panduan pengerjaan:
  `kasus,initial_state,solusi_ditemukan,langkah_solusi,state_diperiksa,waktu_ms,memori_kb`
- **Format `output/log_eksekusi.txt`:**
  Mencatat waktu mulai/selesai, versi Python, sistem operasi, prosesor, perintah eksekusi, metode serta keterbatasan pengukuran, detail hasil tiap kasus (termasuk visualisasi papan, jumlah inversi, waktu tiap ulangan, dan urutan langkah), serta tabel ringkasan akhir.

## 6. Spesifikasi Unit Test (`test_bfs_8puzzle.py`) & Prosedur Eksekusi
- **Cakupan Pengujian (`unittest`):**
  - Validasi representasi state valid dan penolakan state tidak valid (`ValueError`).
  - Akurasi `find_blank` dan `get_neighbors` pada posisi sudut (2 langkah), tepi (3 langkah), dan tengah (4 langkah).
  - Perhitungan jumlah inversi dan deteksi `is_solvable`.
  - Kebenaran serta optimalitas jalur solusi BFS (mulai dari 0 langkah hingga kasus terjauh 31 langkah) serta penanganan kasus tidak solvable.
  - Verifikasi metrik eksperimen, ekspor CSV, penulisan log, dan mode CLI `--demo`.
- **Perintah Eksekusi Standar:**
  ```bash
  python -m unittest -v
  python bfs_8puzzle.py
  python bfs_8puzzle.py --demo 123046758
  ```