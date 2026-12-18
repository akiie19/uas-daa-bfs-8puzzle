# PRD: Implementasi & Pengujian Empiris BFS untuk 8-Puzzle (UAS DAA)

## 1. Ringkasan & Lingkup Jobdesk
- **Proyek:** Analysis of BFS for the 8-Puzzle Problem (Mata Kuliah Desain dan Analisis Algoritma).
- **Penanggung Jawab Teknis:** Abdul Malik Hakim (Koordinator & Implementator Python).
- **Fokus Lingkup:** Hanya membangun program BFS murni berbasis Python CLI, mengeksekusi pengujian empiris terukur (waktu, langkah, state diperiksa, memori), serta mengekspor hasil mentah terstruktur untuk diolah menjadi tabel/grafik laporan oleh Ridho Alfikri dan dipelajari anggota kelompok lain.
- **Di Luar Lingkup:** Pembuatan GUI/web app, implementasi algoritma lain (DFS/A*), atau penulisan bab teori laporan.

## 2. Spesifikasi Masalah 8-Puzzle
- **Representasi State:** Tuple 1 dimensi berisi 9 integer unik `0` sampai `8`, di mana `0` merepresentasikan kotak kosong.
- **Goal State (Default):** `(1, 2, 3, 4, 5, 6, 7, 8, 0)` yang merepresentasikan papan: