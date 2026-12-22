# Analysis of Breadth-First Search (BFS) for the 8-Puzzle Problem

Repositori proyek UAS mata kuliah **Desain dan Analisis Algoritma (DAA)**. Kelompok kami membangun program **Breadth-First Search (BFS)** menggunakan Python Standard Library, memodelkan graf ruang *state* **8-Puzzle**, membuktikan syarat *solvability*, serta mengukur waktu eksekusi dan memori pada 11 konfigurasi uji.

## Anggota Kelompok dan Pembagian Bagian
1. **Abdul Malik Hakim** (Koordinator: Bagian 1 Implementasi Python & Pengujian Unit; Bagian 5 Evaluasi Eksperimen, Grafik, Laporan Akhir & Panduan Presentasi)
2. **Adelia Ningsih** (Bagian 2: Analisis Masalah & Pemodelan 8-Puzzle; Bagian 4: Analisis Kelayakan & Batasan / *Constraint*)
3. **Harshanda Milani Amaliyah** (Bagian 3: Perancangan Algoritma BFS & Analisis Kompleksitas; Bagian 4: Analisis Kelayakan & Batasan / *Constraint*)
4. **Rafly Septian Ramadahan** (-)
5. **Ridho Alfikri** (-)

## Struktur Direktori dan Cara Menjalankan
```text
uas-daa-bfs-8puzzle/
├── README.md                              # Laporan lengkap (Bab 1-7) & panduan presentasi (Bab 8)
├── bfs_8puzzle.py                         # Program utama BFS, pengujian empiris, pembuat grafik, mode demo
├── test_bfs_8puzzle.py                    # Pengujian unit otomatis (17 unit test)
└── output/
    ├── hasil_pengujian_bfs.csv            # Data hasil pengujian terstruktur (K01-K11)
    ├── log_eksekusi.txt                   # Catatan lingkungan, konfigurasi, dan rincian per kasus
    ├── grafik_demo_k03.png                # Ilustrasi penyelesaian kasus K03 (3 langkah)
    ├── grafik_state_vs_langkah.png        # Grafik pertumbuhan state & queue puncak (linear & log10)
    ├── grafik_waktu_dan_memori.png        # Grafik waktu eksekusi median & memori puncak tracemalloc
    └── laporan_akhir_bfs_8puzzle.pdf      # Laporan akhir PDF siap kumpul (termasuk lampiran kode)
```

Jalankan perintah berikut dari direktori proyek:
```bash
python bfs_8puzzle.py                  # Jalankan eksperimen K01-K11 + perbarui CSV, log, dan grafik
python bfs_8puzzle.py --demo 123046758 # Demonstrasi langkah penyelesaian kasus K03 (3 langkah)
python bfs_8puzzle.py --demo 123456870 # Demonstrasi deteksi kasus tidak solvable (K11)
python -m unittest -v                  # Jalankan 17 unit test
```

---

## Bab 1. Pendahuluan dan Rumusan Masalah

### 1.1 Latar Belakang Masalah
Permainan 8-Puzzle menempatkan delapan ubin bernomor 1 sampai 8 dan satu kotak kosong pada papan 3 x 3. Pergeseran ubin ke petak kosong membuka percabangan yang melebar cepat di setiap langkah dan membentuk siklus bolak-balik jika program tidak mencatat riwayat posisi. Kelompok kami memakai persoalan ini pada proyek UAS Desain dan Analisis Algoritma (DAA) untuk menguji pencarian tanpa heuristik (*uninformed search*) dengan algoritma Breadth-First Search (BFS), mulai dari pemodelan graf ruang *state*, jaminan langkah terpendek, hingga pemakaian memori di perangkat nyata.

Sesuai hasil konsultasi dengan dosen pengampu, kelompok memfokuskan implementasi dan pengujian pada algoritma BFS menggunakan Python dan pustaka standar (*Python Standard Library*).

### 1.2 Rumusan Masalah
1. Pemodelan papan 8-Puzzle, aturan gerak kotak kosong, *initial state*, *goal state*, dan graf ruang pencarian agar dapat ditelusuri program.
2. Perancangan BFS memakai antrian FIFO serta struktur tunggal penanda *visited* dan *parent* untuk menghasilkan langkah terpendek tanpa terjebak siklus.
3. Implementasi BFS mandiri dalam Python dengan pemisahan pengukuran waktu eksekusi dan alokasi memori.
4. Penentuan batasan (*constraint*) permainan 8-Puzzle, syarat matematis ketercapaian solusi (*solvability*), serta batas memori BFS.
5. Pengukuran jumlah *state* diperiksa, puncak antrian, waktu eksekusi, dan memori puncak BFS pada 11 kasus uji berkedalaman 0 sampai 31 langkah serta kasus tidak *solvable*.

### 1.3 Pembagian Tugas Anggota Kelompok
Seluruh anggota mempelajari alur BFS, struktur kode, dan angka hasil pengujian untuk sesi presentasi. Tabel berikut memuat pembagian kerja pada laporan akhir:

| No. | Nama Anggota | Bagian | Hasil Kerja yang Diserahkan |
| :---: | :--- | :--- | :--- |
| 1 | **Abdul Malik Hakim** (Koordinator) | Bagian 1 & Bagian 5 | Kode mandiri `bfs_8puzzle.py`, 17 *unit test* pada `test_bfs_8puzzle.py`, rancangan kasus uji `K01` s.d. `K11`, pengukuran waktu dan memori, pembuat grafik otomatis, pembahasan hasil eksperimen, kompilasi laporan PDF, dan panduan presentasi (Bab 5, Bab 6, Bab 7, Bab 8). |
| 2 | **Adelia Ningsih** | Bagian 2 & Bagian 4 | Deskripsi masalah 8-Puzzle, aturan perpindahan kotak kosong, contoh acuan `K03` dan *goal state*, pemodelan `tuple` 9 elemen beserta ukuran graf ruang pencarian (Bab 2), serta analisis batasan dan *solvability* bersama Harshanda (Bab 4). |
| 3 | **Harshanda Milani Amaliyah** | Bagian 3 & Bagian 4 | Alur kerja BFS per lapis kedalaman, *pseudocode*, analisis `collections.deque` FIFO dan kamus `parents`, jejak iterasi antrian, kompleksitas waktu-ruang, *completeness*, *optimality* (Bab 3), serta analisis kebutuhan memori dan kelayakan BFS bersama Adelia (Bab 4). |
| 4 | **Rafly Septian Ramadahan** | - | - |
| 5 | **Ridho Alfikri** | - | - |

---

## Bab 2. Analisis Masalah dan Pemodelan 8-Puzzle
**Penanggung Jawab: Adelia Ningsih** (Bagian 2: *Problem Analysis and Modeling*)

### 2.1 Konsep Permainan 8-Puzzle
8-Puzzle merupakan teka-teki geser pada papan 3 x 3 yang berisi delapan ubin bernomor 1 sampai 8 dan satu kotak kosong. Pemain menggeser ubin yang bertetangga horizontal atau vertikal ke petak kosong hingga susunan papan sama dengan susunan sasaran (*goal state*).

### 2.2 Identifikasi Permasalahan
Program harus mencari urutan pergeseran sah dengan langkah paling sedikit dari susunan awal ke susunan tujuan. Tiga sifat ruang 8-Puzzle menentukan rancangan pencariannya:
1. Satu konfigurasi papan bercabang ke 2 sampai 4 konfigurasi tetangga, sehingga jumlah jalur tumbuh eksponensial terhadap kedalaman langkah.
2. Setiap langkah dapat dibatalkan oleh langkah lawan arah (contohnya `RIGHT` disusul `LEFT`), sehingga program wajib menyimpan *state* yang pernah dikunjungi agar antrian tidak berputar.
3. Separuh dari seluruh permutasi papan berada di luar komponen *goal state*, sehingga program perlu memeriksa syarat *solvability* sebelum menjalankan pencarian.

### 2.3 Penetapan Initial State dan Goal State
*Initial state* adalah susunan papan masukan, sedangkan *goal state* adalah susunan tujuan `1 2 3 / 4 5 6 / 7 8 0` dengan angka `0` sebagai kotak kosong. Seluruh bab pada laporan ini memakai kasus `K03` sebagai contoh acuan:

```text
Initial state (Kasus K03):        Goal state:
1  2  3                           1  2  3
0  4  6                           4  5  6
7  5  8                           7  8  0
```

### 2.4 Aturan Perpindahan Ubin
Pemain hanya boleh menggeser ubin yang bersebelahan lurus (atas, bawah, kiri, atau kanan) dengan kotak kosong. Gerakan diagonal dan lompatan antarpetak dilarang. Program memodelkan setiap langkah sebagai arah gerak kotak kosong (`0`) dalam urutan tetap: `UP` (baris - 1), `DOWN` (baris + 1), `LEFT` (kolom - 1), dan `RIGHT` (kolom + 1).

Letak kotak kosong menentukan jumlah cabang gerakan dari suatu *state*:
- **2 gerakan** di empat petak sudut: `(0,0)`, `(0,2)`, `(2,0)`, `(2,2)`.
- **3 gerakan** di empat petak tepi tengah: `(0,1)`, `(1,0)`, `(1,2)`, `(2,1)`.
- **4 gerakan** di satu petak pusat: `(1,1)`.

Pada `K03`, kotak kosong berangkat dari tepi kiri `(1,0)`. Tiga langkah terpendek menuju *goal state* adalah `RIGHT` (tukar `0` dengan `4`), `DOWN` (tukar `0` dengan `5`), dan `RIGHT` (tukar `0` dengan `8`).

![Jejak penyelesaian kasus K03 dalam 3 langkah](output/grafik_demo_k03.png)
*Gambar 1. Perpindahan kotak kosong pada kasus K03 (`123046758`) menuju goal state (`123456780`) dalam 3 langkah.*

### 2.5 Representasi State dan Pemodelan Ruang Pencarian
Program menyimpan satu konfigurasi papan sebagai `tuple` satu dimensi berisi 9 bilangan bulat unik `0` sampai `8` yang dibaca per baris dari kiri atas ke kanan bawah:
- `initial` (`K03`) : `(1, 2, 3, 0, 4, 6, 7, 5, 8)`
- `goal` : `(1, 2, 3, 4, 5, 6, 7, 8, 0)`

Indeks satu dimensi $i \in \{0, 1, \dots, 8\}$ terhubung dengan koordinat dua dimensi $(\text{baris}, \text{kolom}) \in \{0, 1, 2\}^2$ melalui rumus:
- $\text{baris} = \lfloor i / 3 \rfloor$ dan $\text{kolom} = i \bmod 3$
- $i = 3 \times \text{baris} + \text{kolom}$

Ruang pencarian 8-Puzzle membentuk graf tak berarah $G = (V, E)$ dengan biaya langkah seragam $c = 1$:
- $V$: himpunan *state* yang terhubung dengan *goal state*. Dari $9! = 362.880$ permutasi angka `0..8`, setengahnya yaitu $9!/2 = 181.440$ *state* berada pada komponen *goal*.
- $E$: himpunan sisi transisi sah antar-*state*. Posisi kotak kosong terbagi rata ke 9 petak ($181.440 / 9 = 20.160$ *state* per petak). Jumlah seluruh derajat simpul adalah $20.160 \times (4 \times 2 + 4 \times 3 + 1 \times 4) = 483.840$, sehingga satu komponen terhubung memuat $|E| = 483.840 / 2 = 241.920$ sisi.

---

## Bab 3. Perancangan Algoritma BFS dan Analisis Kompleksitas
**Penanggung Jawab: Harshanda Milani Amaliyah** (Bagian 3: *Algorithm Design and Complexity Analysis*)

### 3.1 Konsep dan Cara Kerja Algoritma BFS
Breadth-First Search (BFS) menelusuri graf lapis demi lapis berdasarkan jarak langkah $d$ dari *initial state*. Program memeriksa habis seluruh *state* pada jarak $d$ sebelum memeriksa *state* pada jarak $d + 1$, serta membangkitkan tetangga secara dinamis saat penelusuran berjalan.

Enam langkah utama fungsi `bfs` pada program:
1. Hitung paritas inversi *initial state* dan *goal state*. Bila keduanya berbeda, kembalikan status tidak *solvable* tanpa membuat antrian.
2. Masukkan *initial state* ke `queue` dan simpan `parents[start] = None` sebagai penanda awal *visited*.
3. Keluarkan (*dequeue*) satu *state* terdepan dari `queue`, lalu tambah penghitung `states_examined`.
4. Cek kesamaan *state* tersebut dengan `goal`. Bila sama, runut balik kamus `parents` untuk menyusun urutan langkah solusi dan hentikan pencarian.
5. Bila belum sama, bangkitkan tetangga sah berurutan `UP`, `DOWN`, `LEFT`, `RIGHT`. Untuk tiap tetangga yang belum ada di `parents`, catat `(state, action)` ke `parents` dan masukkan tetangga itu ke ujung belakang `queue`.
6. Ulangi langkah 3 sampai 5 hingga menemukan `goal` atau `queue` kosong.

### 3.2 Pseudocode BFS
```text
ALGORITMA BFS-8Puzzle(start, goal)
  Masukan : start, goal (tuple 9 elemen berisi angka unik 0..8)
  Keluaran: urutan gerakan terpendek, atau laporan tidak ada solusi

 1  if Inversi(start) mod 2 != Inversi(goal) mod 2 then
 2      return "tidak ada solusi"
 3  Q <- antrian FIFO kosong
 4  ENQUEUE(Q, start)
 5  parent <- kamus kosong
 6  parent[start] <- NIL                  // penanda visited sekaligus induk
 7  while Q tidak kosong do
 8      s <- DEQUEUE(Q)
 9      if s = goal then
10          return SusunJalur(parent, s)
11      for each (aksi, t) in Tetangga(s) do
12          if t belum ada di parent then
13              parent[t] <- (s, aksi)
14              ENQUEUE(Q, t)
15  return "tidak ada solusi"

FUNGSI SusunJalur(parent, s)
 1  jalur <- daftar kosong
 2  while parent[s] != NIL do
 3      (p, aksi) <- parent[s]
 4      tambahkan aksi ke jalur
 5      s <- p
 6  balik urutan jalur
 7  return jalur

FUNGSI Tetangga(s)
 1  daftar <- kosong
 2  (r, c) <- posisi angka 0 pada s
 3  for each (aksi, dr, dc) in [(UP,-1,0), (DOWN,1,0), (LEFT,0,-1), (RIGHT,0,1)] do
 4      if 0 <= r + dr < 3 and 0 <= c + dc < 3 then
 5          t <- salinan s dengan posisi (r,c) dan (r+dr, c+dc) ditukar
 6          tambahkan (aksi, t) ke daftar
 7  return daftar
```

### 3.3 Penggunaan Queue dan Struktur Visited dalam BFS
Antrian (*Queue*) menjalankan aturan **FIFO (*First In, First Out*)**: simpul yang masuk lebih dulu akan keluar lebih dulu. Aturan ini menjaga urutan lapis kedalaman karena semua tetangga baru berjarak $d + 1$ mengantri di belakang sisa simpul berjarak $d$. Penggantian antrian FIFO menjadi tumpukan LIFO (*stack*) mengubah pencarian menjadi Depth-First Search (DFS) yang kehilangan jaminan langkah minimum.

Kami memilih `collections.deque` karena `append` dan `popleft` masing-masing berbiaya waktu konstan $O(1)$, sementara `list.pop(0)` pada `list` Python berbiaya $O(n)$ akibat penggeseran seluruh elemen sisa. Pendampingnya, kamus `parents` (`dict`), menyediakan pemeriksaan keanggotaan rata-rata $O(1)$ di atas kunci `tuple`. Program mendaftarkan tetangga baru ke `parents` tepat pada saat *enqueue* sehingga satu konfigurasi papan masuk ke antrian paling banyak satu kali.

**Tabel 1. Jejak isi queue pada lima iterasi pertama kasus K03 (`123046758`)**

| Iterasi | State Diambil (Dequeue) | State Baru ke Parents & Queue | Isi Queue Setelah Iterasi (Depan ke Belakang) |
| :---: | :--- | :--- | :--- |
| 1 | `123046758` | `023146758` (U), `123746058` (D), `123406758` (R) | `023146758`, `123746058`, `123406758` |
| 2 | `023146758` | `203146758` (R) | `123746058`, `123406758`, `203146758` |
| 3 | `123746058` | `123746508` (R) | `123406758`, `203146758`, `123746508` |
| 4 | `123406758` | `103426758` (U), `123456708` (D), `123460758` (R) | `203146758`, `123746508`, `103426758`, `123456708`, `123460758` |
| 5 | `203146758` | `243106758` (D), `230146758` (R) | `123746508`, `103426758`, `123456708`, `123460758`, `243106758`, `230146758` |

*Keterangan:* `U = UP`, `D = DOWN`, `L = LEFT`, `R = RIGHT`. Pada iterasi ke-8, program mengeluarkan `123456708` dan memasukkan *goal state* `123456780` (`RIGHT`) ke belakang antrian. Program mengeluarkan *goal state* pada iterasi ke-17, cocok dengan catatan `state_diperiksa = 17` dan `state_ditemukan = 30` pada `log_eksekusi.txt`.

### 3.4 Analisis Kompleksitas Waktu dan Ruang
Empat parameter menentukan biaya waktu dan ruang BFS:
- $b$ (*branching factor*): jumlah tetangga per *state*, bernilai 2 sampai 4 dengan rata-rata derajat $24 / 9 \approx 2,67$ (atau sekitar $1,67$ cabang baru setelah dikurangi arah kembali ke induk).
- $d$ (*solution depth*): jumlah langkah solusi terpendek ($0 \le d \le 31$ pada 8-Puzzle).
- $|V|$: jumlah *state* unik yang dicapai, maksimal $9!/2 = 181.440$.
- $|E|$: jumlah sisi transisi pada ruang yang dicapai, maksimal $241.920$.

Perhitungan kompleksitasnya meliputi:
- **Kompleksitas Waktu:** Pada model pohon hingga kedalaman $d$, jumlah simpul yang diperiksa memiliki batas atas $1 + b + b^2 + \dots + b^d = O(b^d)$. Pada graf berhingga 8-Puzzle, kamus `parents` membatasi setiap simpul masuk antrian satu kali dan setiap sisi diperiksa maksimal dari kedua ujungnya, menghasilkan waktu $O(|V| + |E|)$. Penyalinan dan *hashing* satu `tuple` berukuran tetap 9 elemen membutuhkan waktu konstan $O(1)$.
- **Kompleksitas Ruang:** Kamus `parents` menahan seluruh *state* unik yang ditemukan dan `queue` menahan lapis *frontier* aktif, sehingga pemakaian memori tumbuh sebesar $O(b^d)$ pada kedalaman rendah dan berhenti di batas atas $O(|V|)$.

Untuk papan umum berukuran $m = k \times k$ petak, ruang *state* memuat $m!/2$ konfigurasi dan penyalinan per *state* memakan waktu $O(m)$, sehingga batas waktu maupun memori kasus terburuk tumbuh faktorial sebesar $O(m \cdot m!/2)$.

**Tabel 2. Kompleksitas waktu dan ruang tiap bagian program (papan umum $m$ petak dan 8-Puzzle $m = 9$)**

| Bagian Program | Fungsi pada Kode | Waktu (Umum $m$) | Ruang (Umum $m$) | Pada 8-Puzzle ($m = 9$) |
| :--- | :--- | :--- | :--- | :--- |
| Validasi input | `validate_state` | $O(m \log m)$ | $O(m)$ | $O(1)$ konstan (9 elemen) |
| Cek *solvability* | `count_inversions`, `is_solvable` | $O(m^2)$ | $O(m)$ | $O(1)$ konstan (28 pasangan) |
| Pembangkitan tetangga | `find_blank`, `get_neighbors` | $O(m)$ | $O(m)$ | $O(1)$ konstan (maks. 4 tetangga) |
| Penelusuran BFS | `bfs` | $O(m(\lvert V \rvert + \lvert E \rvert))$ | $O(m \lvert V \rvert)$ | Waktu $O(\lvert V \rvert + \lvert E \rvert)$, Ruang $O(\lvert V \rvert)$ |
| Rekonstruksi jalur | `reconstruct_path` | $O(d)$ | $O(d)$ | Maksimal $d = 31$ langkah |

### 3.5 Sifat Completeness dan Optimality
- **Completeness:** BFS menemukan solusi untuk setiap susunan *solvable* dan berhenti pasti untuk susunan tidak *solvable*. Keduanya terjamin pada 8-Puzzle karena derajat percabangan berhingga ($b \le 4$), jumlah *state* berhingga ($181.440$), dan kamus `parents` memutus semua siklus.
- **Optimality:** BFS menghasilkan langkah paling sedikit selama setiap pergeseran bernilai biaya positif yang sama. Pada 8-Puzzle tiap langkah bernilai 1. Antrian FIFO memproses simpul berurutan menurut jarak $0, 1, 2, \dots, d$, sehingga kemunculan pertama `goal` dari depan antrian pasti berada pada jarak minimum $d$. Bila tiap pergeseran memiliki bobot biaya berbeda, pencarian harus beralih ke *Uniform-Cost Search* atau A*.

---

## Bab 4. Analisis Kelayakan dan Batasan (*Feasibility and Constraint Analysis*)
**Penanggung Jawab: Harshanda Milani Amaliyah & Adelia Ningsih** (Bagian 4: *Feasibility and Constraint Analysis*)

### 4.1 Batasan Permainan 8-Puzzle
Tujuh batasan mengikat ruang pencarian dan validasi masukan program:
1. Papan berukuran tetap 3 x 3 (9 petak) berisi delapan ubin `1..8` dan satu kotak kosong `0`.
2. Setiap angka `0` sampai `8` muncul tepat satu kali tanpa duplikasi.
3. Pergeseran hanya berlaku antara kotak kosong dan ubin yang bersebelahan horizontal atau vertikal.
4. Satu langkah hanya menggeser satu ubin dengan biaya seragam 1.
5. Koordinat tujuan wajib berada di rentang baris `0..2` dan kolom `0..2`, membatasi cabang menjadi 2 di sudut, 3 di tepi, dan 4 di pusat.
6. *Goal state* proyek ditetapkan pada `(1, 2, 3, 4, 5, 6, 7, 8, 0)` (`123456780`).
7. Ruang permutasi 9 angka terbelah menjadi dua kelas paritas inversi yang tidak saling terhubung.

### 4.2 Analisis Kondisi Puzzle yang Dapat Diselesaikan (*Solvability*)
**Inversi** adalah pasangan dua ubin bernomor $(a, b)$ dengan $a > b$ yang mana $a$ terletak sebelum $b$ pada urutan baca baris demi baris (angka `0` dilewati). Pada papan berlebar ganjil 3 x 3, suatu *initial state* dapat mencapai *goal state* jika dan hanya jika jumlah inversi keduanya memiliki paritas (genap/ganjil) yang sama.

*Goal state* `123456780` memiliki `0` inversi (genap), sehingga *initial state* yang dapat diselesaikan wajib berinversi **genap**. Bukti ketetapan paritasnya mengikuti efek dua jenis gerakan terhadap urutan baca satu dimensi:
1. **Gerakan horizontal (`LEFT` atau `RIGHT`):** Kotak kosong bertukar tempat dengan ubin di baris yang sama. Urutan kedelapan ubin bernomor tetap, sehingga perubahan inversi $\Delta I = 0$.
2. **Gerakan vertikal (`UP` atau `DOWN`):** Kotak kosong berpindah baris dan membuat satu ubin bernomor $x$ melompati tepat dua ubin bernomor lain ($y, z$):
   - Bila $x$ lebih kecil dari keduanya atau lebih besar dari keduanya, dua inversi bertambah atau berkurang sekaligus ($\Delta I = \pm 2$).
   - Bila nilai $x$ berada di antara $y$ dan $z$, satu inversi bertambah dan satu inversi berkurang ($\Delta I = 0$).

Perubahan sebesar $-2, 0,$ atau $+2$ mempertahankan sisa bagi 2 pada setiap langkah. Pengujian `K10` turut mengonfirmasi keterhubungan penuh komponen genap karena BFS dari satu *state* berinversi 24 menjangkau seluruh `181.440` *state* ($9!/2$). Pada papan berlebar genap seperti 15-Puzzle ($4 \times 4$), gerak vertikal melompati tiga ubin ($\Delta I \in \{\pm 1, \pm 3\}$) sehingga syarat *solvable* wajib ikut menghitung indeks baris kotak kosong.

**Tabel 3. Contoh pemeriksaan solvability pada kasus uji**

| Kasus | Initial State | Pasangan atau Jumlah Inversi | Paritas | Keputusan Program |
| :---: | :--- | :--- | :---: | :--- |
| `K03` | `123046758` | `(6,5)` dan `(7,5)` = **2 inversi** | Genap | *Solvable*, tuntas dalam 3 langkah |
| `K10` | `867254301` | **24 inversi** | Genap | *Solvable*, tuntas dalam 31 langkah (jarak maksimum) |
| `K11` | `123456870` | `(8,7)` = **1 inversi** | Ganjil | Tidak *solvable*, dihentikan sebelum BFS (`state_diperiksa = 0`) |

### 4.3 Analisis Kebutuhan Memori BFS
Konsumsi memori menjadi batas utama BFS karena kamus `parents` dan antrian `queue` harus menyimpan seluruh *state* yang ditemukan di RAM sampai `goal` keluar dari antrian. Sebagai pembanding, DFS hanya menyimpan satu cabang aktif sepanjang $O(d)$.

**Tabel 4. Pertumbuhan memori puncak dan ukuran struktur data BFS (`K01` sampai `K10`)**

| Kasus | Langkah ($d$) | State Diperiksa | State Ditemukan (`parents`) | Queue Puncak | Memori Puncak `tracemalloc` (KB) | Waktu Median (ms) |
| :---: | :---: | ---: | ---: | ---: | ---: | ---: |
| `K01` | 0 | 1 | 1 | 1 | 1,42 | 0,011 |
| `K02` | 1 | 4 | 8 | 5 | 2,22 | 0,014 |
| `K03` | 3 | 17 | 30 | 14 | 2,88 | 0,030 |
| `K04` | 6 | 53 | 91 | 39 | 8,42 | 0,073 |
| `K05` | 10 | 599 | 956 | 358 | 57,40 | 0,792 |
| `K06` | 14 | 5.961 | 9.021 | 3.061 | 1.466,35 | 8,306 |
| `K07` | 18 | 20.827 | 30.897 | 10.071 | 6.104,45 | 30,364 |
| `K08` | 22 | 94.146 | 114.876 | 23.976 | 23.815,47 | 140,978 |
| `K09` | 26 | 163.696 | 174.134 | 24.053 | 33.455,27 | 239,044 |
| `K10` | 31 | 181.439 | 181.440 | 25.134 | 43.787,99 | 263,658 |

Alokasi puncak `tracemalloc` bergerak dari `1,42 KB` pada `K01` ke `43.787,99 KB` (`42,76 MB`) pada `K10`. Saat `K10` mengunjungi seluruh `181.440` *state*, rata-rata pemakaian memori objek Python tercatat `247,1 byte` per *state* (mencakup `tuple` 9 angka, slot *hash table* `dict`, dan pasangan `(parent, action)`). Antrian `queue` pada `K10` berhenti di puncak `25.134` *state* (`13,85%` dari ruang *solvable*), yang membuktikan porsi terbesar RAM dihabiskan oleh tabel `parents`.

Pada papan 4 x 4 (**15-Puzzle**), ruang *solvable* melonjak ke $16!/2 \approx 1,046 \times 10^{13}$ *state*. Dengan beban `247 byte` per *state*, penyimpanan penuh `parents` pada kasus terburuk membutuhkan sekitar **2,58 petabyte** RAM.

### 4.4 Kelebihan dan Kekurangan BFS pada 8-Puzzle
**Tabel 5. Kelebihan dan kekurangan BFS pada persoalan 8-Puzzle**

| Kelebihan | Kekurangan |
| :--- | :--- |
| Menemukan solusi untuk setiap masukan *solvable* (*complete*). | Memori tumbuh sebanding dengan total *state* ditemukan ($O(\lvert V \rvert)$). |
| Menghasilkan jumlah langkah terpendek (*optimal*) untuk biaya langkah seragam. | Termasuk *uninformed search*: memeriksa semua cabang tanpa estimasi jarak ke *goal*. |
| Alur kode ringkas, deterministik, dan mudah diuji per fungsi. | Membuka banyak *state* yang menjauhi susunan *goal*. |
| Bebas dari perancangan fungsi heuristik. | Gagal diskalakan ke 15-Puzzle ($4 \times 4$) atau papan lebih besar. |

### 4.5 Kelayakan BFS dalam Menyelesaikan 8-Puzzle
Data pengujian menunjukkan BFS **layak** dipakai pada 8-Puzzle (3 x 3) karena tiga fakta terukur:
1. Komponen terhubung 8-Puzzle berbatas `181.440` *state*.
2. Kasus terjauh 31 langkah (`K10`) selesai dalam waktu median `263,658 ms` dengan puncak memori objek Python `42,76 MB`.
3. Pengecekan paritas inversi $O(1)$ memangkas kasus tidak *solvable* (`K11`) dalam `0,006 ms` tanpa menelusuri antrian.

Batas kelayakan ini berakhir di ukuran 3 x 3. Papan 4 x 4 ke atas membutuhkan pencarian terinformasi seperti **A*** atau **IDA*** berheuristik *Manhattan distance*, atau **Bidirectional BFS** untuk memotong kedalaman dari dua arah menjadi $O(b^{d/2})$.

---

## Bab 5. Implementasi Program BFS dalam Python
**Penanggung Jawab: Abdul Malik Hakim** (Koordinator, Bagian 1: *Python Implementation and Testing*)

### 5.1 Arsitektur Program dan Pemilihan Pustaka Standar
Saya menulis seluruh logika pencarian di dalam `bfs_8puzzle.py` memakai Python Standard Library tanpa paket pencari jalur pihak ketiga. Program memakai `collections.deque` untuk antrian FIFO, `time.perf_counter`, `tracemalloc`, dan `statistics` untuk pengukuran kinerja, `csv`, `os`, `platform`, `sys`, dan `datetime` untuk ekspor laporan data, serta `argparse` untuk mode CLI. Fungsi pembuat grafik `write_charts` membungkus impor `matplotlib` di dalam `try ... except ImportError` agar solver dan *unit test* tetap berjalan di lingkungan Python murni.

### 5.2 Rincian Implementasi Komponen Inti BFS
Setiap komponen pada panduan proyek dipisahkan ke fungsi mandiri supaya mudah diuji:

1. **Representasi dan Validasi State (`GOAL_STATE`, `validate_state`)**
   Program menyimpan papan sebagai `tuple` 9 angka seperti `GOAL_STATE = (1, 2, 3, 4, 5, 6, 7, 8, 0)`. Tipe `tuple` bersifat *immutable* dan *hashable* sehingga dapat langsung menjadi kunci `dict` `parents`. Fungsi `validate_state` memeriksa tipe `tuple`, panjang 9 elemen, himpunan angka `0..8`, serta menolak tipe `bool` karena `bool` merupakan subtipe `int` di Python.

2. **Pemeriksaan Solvability (`count_inversions`, `is_solvable`)**
   Fungsi `count_inversions` membuang angka `0` lalu menghitung pasangan indeks $(i, j)$ dengan $i < j$ dan `tiles[i] > tiles[j]`. Fungsi `is_solvable` membandingkan sisa bagi 2 (`% 2`) terhadap `goal` di baris awal `bfs()`.

3. **Penentuan Posisi Kosong dan Pembangkitan Tetangga (`find_blank`, `get_neighbors`)**
   Fungsi `find_blank` memanggil `divmod(state.index(0), 3)` untuk mendapatkan `(baris, kolom)` kotak kosong. Fungsi `get_neighbors` menguji empat pergeseran `MOVES` (`UP`, `DOWN`, `LEFT`, `RIGHT`) yang masih berada di rentang indeks `0..2`, menukar elemen pada salinan `list`, lalu membungkusnya kembali menjadi `tuple`.

4. **Penelusuran BFS dan Struktur Tunggal Visited-Parent (`bfs`)**
   Fungsi `bfs` menggabungkan penanda *visited* dan pencatat induk ke dalam satu kamus `parents = {start: None}` agar program hanya memelihara satu *hash table*. Sebuah tetangga `nxt` belum pernah ditemukan bila `nxt not in parents`. Saat syarat itu terpenuhi, program mencatat `parents[nxt] = (state, action)` dan memanggil `queue.append(nxt)`. Selama pencarian, fungsi menghitung `states_examined` (jumlah `popleft`), `states_discovered` (`len(parents)`), dan `max_queue_size` (ukuran puncak `queue`).

```python
    queue = deque([start])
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
```

5. **Rekonstruksi Jalur Solusi (`reconstruct_path`)**
   Saat `state == goal`, `reconstruct_path(parents, state)` menelusuri pasangan `(prev, action) = parents[current]` mundur sampai `parents[start] is None`, lalu membalik urutan `actions` dan `states`.

6. **Pemisahan Pengukuran Waktu dan Memori (`run_experiment`)**
   Pelacak `tracemalloc` menyadap setiap alokasi objek dan memperlambat waktu jalan Python sekitar lima kali lipat. Untuk mencegah bias tersebut, `run_experiment` mengukur waktu lebih dulu sebanyak 5 kali memakai `time.perf_counter()` tanpa `tracemalloc` dan mengambil nilai **median**, kemudian menjalankan `bfs` satu kali tersendiri di bawah `tracemalloc` untuk mengambil puncak memori (KB).

### 5.3 Verifikasi Kebenaran dengan 17 Unit Test dan Bukti Eksekusi
Berkas `test_bfs_8puzzle.py` menguji seluruh fungsi melalui **17 *unit test*** pada modul `unittest`: penolakan input cacat (`list`, panjang salah, duplikat, string, `bool`), koordinat `find_blank`, jumlah tetangga di sudut/tepi/pusat, nilai inversi, kasus `start == goal` (0 langkah), simulasi ulang langkah hasil BFS hingga mendarat di `GOAL_STATE` sampai kedalaman 31 langkah (`K10`), penulisan CSV, log, ketiga file grafik PNG (`test_write_charts`), serta parser CLI `--demo` (termasuk karakter `_` sebagai ganti `0`).

Keluaran mode demonstrasi pada kasus `K03` (`123046758`) dan kasus tidak *solvable* `K11` (`123456870`):

```text
$ python bfs_8puzzle.py --demo 123046758
Initial state:
1 2 3
_ 4 6
7 5 8

Goal state:
1 2 3
4 5 6
7 8 _

Solusi ditemukan: 3 langkah

Langkah 1: kotak kosong RIGHT
1 2 3
4 _ 6
7 5 8

Langkah 2: kotak kosong DOWN
1 2 3
4 5 6
7 _ 8

Langkah 3: kotak kosong RIGHT
1 2 3
4 5 6
7 8 _

Urutan langkah  : RIGHT DOWN RIGHT
State diperiksa : 17
State ditemukan : 30
Queue puncak    : 14
Waktu           : 0.092 ms
```

```text
$ python bfs_8puzzle.py --demo 123456870
Initial state:
1 2 3
4 5 6
8 7 _

Goal state:
1 2 3
4 5 6
7 8 _

Tidak solvable (inversi initial=1, goal=0; paritas berbeda). Goal tidak dapat dicapai.
```

---

## Bab 6. Konfigurasi Eksperimen, Hasil Pengujian, dan Pembahasan
**Penanggung Jawab: Abdul Malik Hakim** (Bagian 5: *Experimental Evaluation and Documentation*)

### 6.1 Lingkungan Pengujian dan Prosedur Reproduksibilitas
Saya menjalankan seluruh pengujian pada satu mesin dan satu sesi eksekusi agar perbandingan antarkasus konsisten:
- **Sistem Operasi:** `Windows-11-10.0.26300-SP0`
- **Prosesor:** `Intel64 Family 6 Model 154 Stepping 3, GenuineIntel, 16 core logis`
- **Interpreter Python:** `3.13.7 (CPython)`
- **Waktu Eksekusi Pengujian:** `2026-12-22T21:44:35` s.d. `2026-12-22T21:44:42`
- **Prosedur Pengulangan:** Tiap kasus dijalankan 5 kali dengan `time.perf_counter()` untuk memperoleh median dan rentang waktu (ms), disusul 1 eksekusi terpisah memakai `tracemalloc` untuk mencatat memori puncak objek Python (KB). Seluruh tabel CSV, log, dan grafik PNG dapat dibuat ulang lewat perintah `python bfs_8puzzle.py`.

### 6.2 Rancangan Konfigurasi Kasus Uji (`K01` sampai `K11`)
Kelompok menyusun 11 konfigurasi uji berdasarkan kedalaman langkah optimal hasil BFS dari $d = 0$ sampai diameter maksimum 8-Puzzle ($d = 31$), ditambah satu konfigurasi berinversi ganjil:
1. **Kedalaman rendah (`K01` s.d. `K04`, $d \in \{0, 1, 3, 6\}$):** Kasus sudah di tujuan (`K01`), satu langkah (`K02`), kasus acuan pemodelan 3 langkah (`K03`), dan 6 langkah (`K04`).
2. **Kedalaman menengah (`K05` s.d. `K07`, $d \in \{10, 14, 18\}$):** Fase pertumbuhan dari ratusan *state* (`956` pada `K05`) ke puluhan ribu *state* (`30.897` pada `K07`).
3. **Kedalaman tinggi hingga maksimum (`K08` s.d. `K10`, $d \in \{22, 26, 31\}$):** Pengujian beban puncak ketika BFS menjangkau mayoritas hingga seluruh komponen *solvable* (`K10 = 867254301` berjarak maksimum 31 langkah dari `123456780`).
4. **Kasus tidak *solvable* (`K11`, `123456870`):** Pertukaran ubin `7` dan `8` (1 inversi, ganjil) untuk menguji penghentian awal.

### 6.3 Data dan Tabel Hasil Eksperimen
**Tabel 6. Hasil pengujian empiris BFS pada 11 konfigurasi uji 8-Puzzle**

| Kasus | Initial State | Inversi | Solusi? | Langkah ($d$) | State Diperiksa | State Ditemukan | Queue Puncak | Waktu Median (ms) | Rentang 5 Ulangan (ms) | Memori Puncak (KB) | Byte / State |
| :---: | :--- | ---: | :---: | :---: | ---: | ---: | ---: | ---: | :---: | ---: | ---: |
| `K01` | `123456780` | 0 | Ya | 0 | 1 | 1 | 1 | 0,011 | 0,009 s.d. 0,023 | 1,42 | 1.454,1 |
| `K02` | `123456708` | 0 | Ya | 1 | 4 | 8 | 5 | 0,014 | 0,012 s.d. 0,028 | 2,22 | 284,2 |
| `K03` | `123046758` | 2 | Ya | 3 | 17 | 30 | 14 | 0,030 | 0,027 s.d. 0,044 | 2,88 | 98,3 |
| `K04` | `413726058` | 8 | Ya | 6 | 53 | 91 | 39 | 0,073 | 0,069 s.d. 0,248 | 8,42 | 94,7 |
| `K05` | `162573048` | 8 | Ya | 10 | 599 | 956 | 358 | 0,792 | 0,742 s.d. 0,850 | 57,40 | 61,5 |
| `K06` | `813402765` | 12 | Ya | 14 | 5.961 | 9.021 | 3.061 | 8,306 | 8,173 s.d. 9,736 | 1.466,35 | 166,4 |
| `K07` | `316745028` | 10 | Ya | 18 | 20.827 | 30.897 | 10.071 | 30,364 | 29,910 s.d. 32,725 | 6.104,45 | 202,3 |
| `K08` | `387512460` | 16 | Ya | 22 | 94.146 | 114.876 | 23.976 | 140,978 | 139,226 s.d. 142,557 | 23.815,47 | 212,3 |
| `K09` | `518673024` | 16 | Ya | 26 | 163.696 | 174.134 | 24.053 | 239,044 | 233,666 s.d. 246,793 | 33.455,27 | 196,7 |
| `K10` | `867254301` | 24 | Ya | 31 | 181.439 | 181.440 | 25.134 | 263,658 | 262,899 s.d. 267,311 | 43.787,99 | 247,1 |
| `K11` | `123456870` | 1 | Tidak | - | 0 | 0 | 0 | 0,006 | 0,006 s.d. 0,012 | 0,41 | - |

*Catatan:* `Byte / State` dihitung dari `(Memori Puncak KB x 1024) / State Ditemukan`. Pada `K01` s.d. `K04`, alokasi minimum awal struktur `dict` dan `deque` CPython masih mendominasi karena jumlah *state* berada di bawah 100. Mulai `K06` s.d. `K10`, biaya per *state* berada di rentang `166` sampai `247` byte.

### 6.4 Visualisasi Grafik Hasil Eksperimen

![Grafik pertumbuhan jumlah state terhadap kedalaman solusi](output/grafik_state_vs_langkah.png)
*Gambar 2. Pertumbuhan state ditemukan, state diperiksa, dan queue puncak terhadap kedalaman solusi $d$ pada skala linear (kiri) dan logaritmik $\log_{10}$ (kanan).*

![Grafik waktu eksekusi median dan memori puncak BFS](output/grafik_waktu_dan_memori.png)
*Gambar 3. Waktu eksekusi median dalam milidetik (kiri) dan memori puncak `tracemalloc` (kanan) pada kasus solvable `K01` sampai `K10`.*

### 6.5 Pembahasan Hasil Pengujian BFS
1. **Fase Pertumbuhan Eksponensial ($d \le 18$) lalu Saturasi Ruang State ($d \ge 22$)**
   Pada skala logaritmik Gambar 2B, jumlah *state* ditemukan naik mengikuti garis eksponensial dari $d = 1$ (`8` *state*) hingga $d = 14$ (`9.021` *state*) dan $d = 18$ (`30.897` *state*), setara faktor lipat rata-rata $(30.897)^{1/18} \approx 1,78$ per langkah kedalaman. Memasuki $d = 22$ (`K08`, `114.876` *state* atau `63,31%` ruang *solvable*), `K09` ($d = 26$, `174.134` *state* atau `95,97%`), hingga `K10` ($d = 31$, `181.440` *state* atau `100%`), kurva melandai ke batas atas `181.440` karena mayoritas tetangga baru sudah tercatat di `parents` pada lapis sebelumnya.

2. **Puncak Antrian Tertahan di Sekitar 25 Ribu State**
   Kolom `Queue Puncak` naik hingga `23.976` pada `K08` ($d = 22$), lalu mendatar di `24.053` pada `K09` dan `25.134` pada `K10`. Lebar lapis (*level width*) graf 8-Puzzle mencapai titik terlebar di kedalaman 20 sampai 24 langkah lalu menyempit kembali menjelang kedalaman 31. Sementara `queue` berhenti membesar di 25 ribu elemen, kamus `parents` terus menumpuk sampai `181.440` elemen dan menjadi pemakai utama RAM.

3. **Waktu Sebanding dengan Jumlah State, sedangkan Jumlah Inversi Tidak Mengukur Kedalaman**
   Waktu median bergerak mengikuti `State Diperiksa`: `8,306 ms` untuk `5.961` *state* (`K06`), `140,978 ms` untuk `94.146` *state* (`K08`), dan `263,658 ms` untuk `181.439` *state* (`K10`, sekitar `1,45` mikrodetik per *state*). Sebaran data juga membuktikan bahwa jumlah inversi tidak mencerminkan panjang langkah:
   - `K04` dan `K05` sama-sama memiliki **8 inversi**, namun `K04` selesai dalam 6 langkah (`53` *state*) sedangkan `K05` butuh 10 langkah (`599` *state*).
   - `K06` memiliki **12 inversi** dan selesai dalam 14 langkah (`5.961` *state*), sedangkan `K07` yang hanya memiliki **10 inversi** butuh 18 langkah (`20.827` *state*).
   - `K08` dan `K09` sama-sama berinversi **16**, namun langkahnya terpaut dari 22 menjadi 26 langkah (`140,978 ms` vs `239,044 ms`).

4. **Penghematan Uji Inversi pada Kasus Tidak Solvable (`K11`)**
   Pada `K11` (`123456870`, 1 inversi), uji paritas menghentikan pencarian dalam `0,006 ms` dengan memori `0,41 KB` dan `0` *state* diperiksa. Tanpa uji paritas di awal, BFS harus menguras seluruh `181.440` *state* pada komponen ganjil hingga antrian habis, yang memakan sekitar `264 ms` dan `42,76 MB` RAM untuk hasil akhir tanpa solusi.

---

## Bab 7. Kesimpulan dan Saran

### 7.1 Kesimpulan
1. Graf ruang *state* 8-Puzzle dengan representasi `tuple` 9 angka dan empat arah gerak kotak kosong memiliki derajat percabangan 2 sampai 4 (rata-rata $2,67$), dengan ukuran komponen *solvable* sebesar $9!/2 = 181.440$ *state* dan $241.920$ sisi.
2. Kombinasi antrian FIFO `collections.deque` ($O(1)$) dan kamus tunggal `parents` menjamin BFS menemukan langkah terpendek (*complete* dan *optimal*) dalam waktu $O(|V| + |E|)$ dan ruang $O(|V|)$.
3. Seluruh **17 *unit test*** pada `test_bfs_8puzzle.py` lulus dan memverifikasi solusi optimal dari kedalaman 0 sampai 31 langkah serta pembuatan CSV, log, dan grafik.
4. Pengecekan paritas jumlah inversi menghentikan kasus tidak *solvable* (`K11`) dalam `0,006 ms` dan memori `0,41 KB` dengan `0` *state* diperiksa.
5. Pada kasus terjauh 31 langkah (`K10`), BFS memeriksa `181.439` *state*, menemukan seluruh `181.440` *state* *solvable*, mencatat `queue` puncak `25.134` *state*, selesai dalam median `263,658 ms`, dan memakai memori puncak `43.787,99 KB` (`42,76 MB`). BFS layak untuk 8-Puzzle (3 x 3), namun tidak layak untuk 15-Puzzle (4 x 4) karena lonjakan ruang faktorial $O(m \cdot m!/2)$.

### 7.2 Saran Pengembangan
1. Pemangkasan jumlah *state* diperiksa pada 8-Puzzle dengan tetap menjaga langkah minimum dapat memakai **Bidirectional BFS** dari *initial* dan *goal*, atau algoritma **A*** berheuristik *Manhattan distance*.
2. Perluasan ke papan 4 x 4 (15-Puzzle) memerlukan algoritma hemat memori **IDA*** serta penyesuaian fungsi `is_solvable` agar menghitung posisi baris kotak kosong.

---

## Bab 8. Dokumentasi Presentasi dan Panduan Demonstrasi
**Penanggung Jawab: Abdul Malik Hakim** (Bagian 5: *Presentation Guide & Live Demo*)

### 8.1 Urutan Slide dan Pembagian Bicara

#### Slide 1: Judul Proyek dan Identitas Kelompok
- **Pembicara:** Abdul Malik Hakim (Koordinator)
- **Isi Slide:**
  - Judul: *Analysis of Breadth-First Search (BFS) for the 8-Puzzle Problem*
  - Fokus proyek: implementasi mandiri dan pengujian empiris BFS pada Python Standard Library.
  - Daftar anggota kelompok:
    1. Abdul Malik Hakim (Koordinator: Implementasi Python, Pengujian & Evaluasi Eksperimen)
    2. Adelia Ningsih (Pemodelan Masalah & Analisis *Constraint*)
    3. Harshanda Milani Amaliyah (Perancangan BFS, Kompleksitas & Analisis *Constraint*)
    4. Rafly Septian Ramadahan (-)
    5. Ridho Alfikri (-)

#### Slide 2: Analisis Masalah dan Pemodelan 8-Puzzle
- **Pembicara:** Adelia Ningsih
- **Isi Slide:**
  - Papan 3 x 3 berisi ubin `1..8` dan kotak kosong `0`, sasaran `1 2 3 / 4 5 6 / 7 8 0`.
  - Representasi `tuple` 9 elemen, contoh acuan `K03 = (1, 2, 3, 0, 4, 6, 7, 5, 8)`.
  - Cabang gerak kotak kosong (`UP`, `DOWN`, `LEFT`, `RIGHT`): 2 di sudut, 3 di tepi, 4 di pusat.
  - Ukuran graf terhubung: $9!/2 = 181.440$ *state* dan $241.920$ sisi dari total $362.880$ permutasi.
  - Gambar: `output/grafik_demo_k03.png` (3 langkah: `RIGHT`, `DOWN`, `RIGHT`).

#### Slide 3: Cara Kerja BFS, Struktur Data Queue, dan Kompleksitas
- **Pembicara:** Harshanda Milani Amaliyah
- **Isi Slide:**
  - Penelusuran lapis demi lapis ($d = 0, 1, 2, \dots$) dengan antrian FIFO `collections.deque` ($O(1)$).
  - Kamus tunggal `parents` mencatat *state* saat *enqueue*, merangkap *visited* $O(1)$ dan jejak induk.
  - Kompleksitas waktu $O(b^d)$ pada pohon atau $O(|V| + |E|)$ pada graf; ruang $O(b^d)$ hingga $O(|V|)$ dengan $b \in [2, 4]$ dan $0 \le d \le 31$.
  - Sifat *complete* (ruang berhingga) dan *optimal* (biaya tiap geseran seragam = 1).

#### Slide 4: Implementasi Mandiri Python & Demonstrasi Program
- **Pembicara:** Abdul Malik Hakim
- **Isi Slide:**
  - Murni Python Standard Library (`deque`, `perf_counter`, `tracemalloc`, `unittest`), diverifikasi dengan **17 *unit test***.
  - Pengukuran waktu (median 5 ulangan tanpa `tracemalloc`) dipisahkan dari pengukuran memori puncak (`tracemalloc`).
- **Urutan Live Demo di Terminal:**
  ```bash
  python -m unittest -v
  python bfs_8puzzle.py --demo 123046758
  python bfs_8puzzle.py --demo 123456870
  ```

#### Slide 5: Analisis Constraint, Solvability, dan Kebutuhan Memori
- **Pembicara:** Harshanda Milani Amaliyah & Adelia Ningsih
- **Isi Slide:**
  - Syarat *solvable* papan 3 x 3: jumlah inversi wajib **genap** (sama dengan *goal* `123456780` berinversi 0); gerak horizontal mengubah inversi $0$, gerak vertikal mengubah inversi $-2, 0,$ atau $+2$.
  - Pada `K10` ($d = 31$), `parents` menyimpan `181.440` *state* dengan memori puncak `43.787,99 KB` (`42,76 MB`, ~`247,1 byte/state`) dan `queue` puncak `25.134` *state*.
  - Layak untuk 8-Puzzle (`0,26` detik, `42,76` MB), tidak layak untuk 15-Puzzle ($16!/2 \approx 1,046 \times 10^{13}$ *state* $\approx 2,58$ PB).

#### Slide 6: Evaluasi Eksperimen (`K01` s.d. `K11`) dan Kesimpulan
- **Pembicara:** Abdul Malik Hakim
- **Isi Slide:**
  - Tabel 6 serta `grafik_state_vs_langkah.png` dan `grafik_waktu_dan_memori.png`.
  - Pertumbuhan eksponensial hingga $d = 18$ (`30.897` *state*), lalu saturasi menuju batas `181.440` pada $d = 22..31$.
  - Inversi bukan ukuran jarak langkah: `K06` (12 inversi) selesai 14 langkah, sedangkan `K07` (10 inversi) butuh 18 langkah.
  - Uji inversi `K11` selesai dalam `0,006 ms` (`0` *state* diperiksa), menghemat penelusuran `181.440` *state* komponen ganjil.

### 8.2 Catatan Angka & Konsep Kunci untuk Tanya Jawab Dosen
- **Pemilihan `tuple` dibanding `list` untuk *state*:** `tuple` bersifat *immutable* dan *hashable* sehingga dapat langsung menjadi kunci `dict` `parents` dengan waktu akses rata-rata $O(1)$, sedangkan `list` bersifat *mutable* dan tidak dapat di-*hash*.
- **Pemilihan `collections.deque` dibanding `list` untuk *Queue*:** `deque.popleft()` berjalan dalam $O(1)$, sedangkan `list.pop(0)` berjalan dalam $O(n)$ karena menggeser seluruh elemen sisa.
- **Selisih `181.440` *state* ditemukan dan `181.439` *state* diperiksa pada `K10` ($d = 31$):** Pada jarak 31 langkah dari `K10`, hanya ada dua *state* (salah satunya `GOAL_STATE`). Saat `GOAL_STATE` keluar dari antrian pada urutan ke-`181.439`, program langsung berhenti sehingga 1 *state* terakhir di dalam `queue` tidak perlu dikeluarkan.
- **Pencatatan `parents` saat *enqueue*:** Mendaftarkan tetangga ke `parents` sebelum masuk `queue` mencegah beberapa simpul di lapis yang sama memasukkan tetangga kembar ke antrian.
