# Analysis of Breadth-First Search (BFS) for the 8-Puzzle Problem

Repositori proyek UAS mata kuliah **Desain dan Analisis Algoritma (DAA)** untuk implementasi mandiri, pemodelan ruang *state*, analisis kompleksitas serta *solvability*, dan evaluasi empiris algoritma **Breadth-First Search (BFS)** pada permainan **8-Puzzle** menggunakan Python.

## Anggota Kelompok dan Pembagian Bagian
1. **Abdul Malik Hakim** (Koordinator: Bagian 1 Implementasi Python & Pengujian; Bagian 5 Evaluasi Eksperimen, Grafik, Laporan Akhir & Dokumentasi Presentasi)
2. **Adelia Ningsih** (Bagian 2: Analisis Masalah dan Pemodelan 8-Puzzle)
3. **Harshanda Milani Amaliyah** (Bagian 3: Perancangan Algoritma BFS dan Analisis Kompleksitas)
4. **Rafly Septian Ramadahan** (Bagian 4: Analisis Kelayakan dan Batasan / *Constraint*)

## Struktur Direktori dan Cara Menjalankan
```text
uas-daa-bfs-8puzzle/
├── README.md                              # Laporan lengkap seluruh anggota (Bab 1-7) & panduan presentasi
├── bfs_8puzzle.py                         # Program utama BFS, pengujian empiris, pembuat grafik, dan mode demo
├── test_bfs_8puzzle.py                    # Pengujian unit otomatis (17 unit test)
└── output/
    ├── hasil_pengujian_bfs.csv            # Data hasil pengujian terstruktur (K01-K11)
    ├── log_eksekusi.txt                   # Catatan lingkungan, konfigurasi, dan rincian per kasus
    ├── grafik_demo_k03.png                # Ilustrasi penyelesaian kasus K03 (3 langkah)
    ├── grafik_state_vs_langkah.png        # Grafik pertumbuhan state & queue puncak (linear & log10)
    ├── grafik_waktu_dan_memori.png        # Grafik waktu eksekusi median & memori puncak tracemalloc
    └── laporan_akhir_bfs_8puzzle.pdf      # Laporan akhir PDF siap kumpul (termasuk lampiran kode)
```

Perintah eksekusi dari direktori proyek:
```bash
python bfs_8puzzle.py                  # Jalankan eksperimen K01-K11 + perbarui CSV, log, dan grafik di output/
python bfs_8puzzle.py --demo 123046758 # Demonstrasi langkah penyelesaian kasus K03 (3 langkah)
python bfs_8puzzle.py --demo 123456870 # Demonstrasi deteksi dini kasus tidak solvable (K11)
python -m unittest -v                  # Jalankan seluruh unit test
```

---

## Bab 1. Pendahuluan dan Rumusan Masalah

### 1.1 Latar Belakang Masalah
Permainan 8-Puzzle merupakan persoalan pencarian jalur pada papan berukuran 3 x 3 yang memuat delapan ubin bernomor 1 sampai 8 serta satu kotak kosong. Meskipun aturan geraknya sederhana, urutan pergeseran ubin membentuk pohon percabangan yang melebar cepat dan dapat berputar kembali ke susunan sebelumnya apabila tidak dikendalikan. Persoalan ini digunakan pada mata kuliah Desain dan Analisis Algoritma (DAA) untuk menguji penerapan algoritma penelusuran graf tanpa informasi heuristik (*uninformed search*), khususnya Breadth-First Search (BFS), dari sisi pemodelan ruang *state*, jaminan solusi terpendek, hingga batas pemakaian memori pada komputer nyata.

Sesuai keputusan kelompok saat konsultasi proyek UAS, laporan ini memusatkan implementasi dan evaluasi secara mendalam pada satu algoritma, yaitu Breadth-First Search (BFS) dengan bahasa pemrograman Python menggunakan pustaka standar (*Python Standard Library*).

### 1.2 Rumusan Masalah
1. Bagaimana memodelkan papan 8-Puzzle, aturan perpindahan ubin, *initial state*, *goal state*, dan ruang pencariannya ke dalam struktur graf yang dapat ditelusuri oleh komputer?
2. Bagaimana merancang algoritma BFS menggunakan struktur data antrian FIFO dan pencatat *visited* sekaligus *parent* agar selalu menemukan urutan langkah terpendek tanpa terjebak siklus?
3. Bagaimana mengimplementasikan algoritma BFS secara mandiri dalam Python serta memisahkan pengujian waktu eksekusi dan alokasi memori secara akurat?
4. Apa saja batasan (*constraint*) permainan 8-Puzzle, syarat matematis suatu susunan dapat diselesaikan (*solvability*), serta batas kelayakan memori BFS?
5. Bagaimana perilaku empiris jumlah *state* diperiksa, ukuran puncak antrian, waktu eksekusi, dan memori puncak BFS ketika diuji pada 11 konfigurasi dengan kedalaman solusi 0 hingga 31 langkah serta kasus tidak *solvable*?

### 1.3 Pembagian Tugas Anggota Kelompok
Seluruh anggota bertanggung jawab memahami alur BFS, implementasi kode, dan hasil eksperimen. Rincian kontribusi penulisan dan teknis pada laporan akhir ini adalah sebagai berikut:

| No. | Nama Anggota | Bagian dan Tanggung Jawab Utama |
| :--- | :--- | :--- |
| 1 | **Abdul Malik Hakim** (Koordinator) | Koordinasi teknis kelompok, implementasi mandiri program BFS Python (`bfs_8puzzle.py`) beserta *unit test* (`test_bfs_8puzzle.py`), eksekusi pengujian waktu dan memori (Bagian 1). |
| 2 | **Adelia Ningsih** | Analisis masalah 8-Puzzle, aturan perpindahan ubin, penetapan *initial state* dan *goal state*, serta pemodelan representasi *state* dan ruang pencarian (Bagian 2). |
| 3 | **Harshanda Milani Amaliyah** | Perancangan alur kerja BFS, penyusunan *pseudocode*, analisis struktur data *Queue* FIFO, kompleksitas waktu dan ruang, serta sifat *completeness* dan *optimality* (Bagian 3). |
| 4 | **Rafly Septian Ramadahan** | Analisis batasan permainan, pembuktian syarat *solvability* berbasis paritas inversi, analisis kebutuhan memori, kelebihan dan kekurangan, serta kelayakan BFS (Bagian 4). |
| 5 | **Abdul Malik Hakim** | Perancangan konfigurasi eksperimen `K01` sampai `K11`, pengolahan data hasil pengukuran, pembuatan grafik eksperimen otomatis pada `bfs_8puzzle.py`, pembahasan empiris, penyusunan laporan akhir PDF, dan dokumentasi presentasi (Bagian 5). |

## Bab 2. Analisis Masalah dan Pemodelan 8-Puzzle
**Penanggung Jawab: Adelia Ningsih** (*Problem Analysis and Modeling*)

### 2.1 Konsep Permainan 8-Puzzle
8-Puzzle adalah permainan teka-teki geser pada papan berukuran 3 x 3 yang berisi delapan ubin bernomor 1 sampai 8 dan satu kotak kosong. Pemain menggeser ubin yang bersebelahan secara horizontal atau vertikal ke posisi kotak kosong hingga susunan angka pada papan mencapai susunan tujuan (*goal state*).

### 2.2 Identifikasi Permasalahan
Persoalan komputasi utama pada 8-Puzzle adalah menemukan urutan gerakan sah dengan jumlah langkah paling sedikit dari susunan awal menuju susunan tujuan. Tantangan pencariannya meliputi tiga hal:
1. Setiap *state* bercabang ke 2 sampai 4 *state* tetangga, sehingga jumlah kemungkinan jalur yang harus diperiksa bertambah secara eksponensial terhadap kedalaman langkah.
2. Gerakan sah bersifat bolak-balik (misalnya menggeser kotak kosong ke kanan lalu segera ke kiri akan mengembalikan papan ke susunan semula), sehingga *state* yang pernah ditemukan wajib dicatat agar penelusuran tidak berputar tanpa henti.
3. Tidak semua susunan awal dapat mencapai susunan tujuan melalui pergeseran ubin yang sah, sehingga program perlu mengenali susunan yang mustahil diselesaikan sebelum menelusuri ruang pencarian.

### 2.3 Penetapan Initial State dan Goal State
*Initial state* merupakan konfigurasi awal papan yang diberikan sebagai masukan, sedangkan *goal state* adalah konfigurasi sasaran yang disepakati kelompok. Angka `0` digunakan untuk mewakili kotak kosong. Sebagai contoh acuan yang dipakai secara konsisten di seluruh bab laporan ini, digunakan kasus uji `K03`:

```text
Initial state (Kasus K03):        Goal state:
1  2  3                           1  2  3
0  4  6                           4  5  6
7  5  8                           7  8  0
```

### 2.4 Aturan Perpindahan Ubin
Hanya ubin yang bersebelahan secara horizontal atau vertikal dengan kotak kosong yang boleh digeser; gerakan diagonal maupun melompati ubin lain tidak diperbolehkan. Di dalam program, setiap langkah dimodelkan secara ekuivalen sebagai arah perpindahan kotak kosong (`0`) dengan urutan pembacaan tetap: `UP` (baris - 1), `DOWN` (baris + 1), `LEFT` (kolom - 1), dan `RIGHT` (kolom + 1).

Jumlah gerakan sah dari suatu *state* bergantung pada letak kotak kosong di papan 3 x 3:
- **2 gerakan** apabila kotak kosong berada di salah satu dari 4 petak sudut: `(0,0)`, `(0,2)`, `(2,0)`, atau `(2,2)`.
- **3 gerakan** apabila kotak kosong berada di salah satu dari 4 petak tepi tengah: `(0,1)`, `(1,0)`, `(1,2)`, atau `(2,1)`.
- **4 gerakan** apabila kotak kosong berada tepat di petak pusat `(1,1)`.

Pada contoh kasus `K03` di atas, kotak kosong mula-mula berada di posisi `(1,0)` (tepi kiri). Solusi terpendek menuju *goal state* tercapai dalam 3 langkah berurutan: `RIGHT` (menukar `0` dengan ubin `4`), `DOWN` (menukar `0` dengan ubin `5`), lalu `RIGHT` (menukar `0` dengan ubin `8`).

![Jejak penyelesaian kasus K03 dalam 3 langkah](output/grafik_demo_k03.png)
*Gambar 1. Ilustrasi perpindahan kotak kosong pada kasus K03 (`123046758`) hingga mencapai goal state (`123456780`) dalam 3 langkah.*

### 2.5 Representasi State dan Pemodelan Ruang Pencarian
Setiap *state* merepresentasikan satu susunan lengkap kedelapan ubin dan kotak kosong pada satu waktu. Di dalam program, satu *state* disimpan sebagai `tuple` satu dimensi berisi 9 bilangan bulat unik dari `0` sampai `8` yang dibaca baris demi baris dari kiri ke kanan:

- `initial` (`K03`) : `(1, 2, 3, 0, 4, 6, 7, 5, 8)`
- `goal` : `(1, 2, 3, 4, 5, 6, 7, 8, 0)`

Pemetaan antara indeks satu dimensi $i \in \\{0, 1, \dots, 8\\}$ dan koordinat papan dua dimensi $(\text{baris}, \text{kolom})$ dengan $\text{baris}, \text{kolom} \in \\{0, 1, 2\\}$ mengikuti hubungan:
- $\text{baris} = \lfloor i / 3 \rfloor$ dan $\text{kolom} = i \bmod 3$
- $i = 3 \times \text{baris} + \text{kolom}$

Secara formal, ruang pencarian 8-Puzzle dimodelkan sebagai persoalan ruang *state* $(S, s_0, s_g, A, T, c)$ atau graf tak berarah $G = (V, E)$:
- $V = S$: himpunan *state* papan yang dapat dicapai dari *initial state*. Dari seluruh $9! = 362.880$ permutasi sembilan angka `0` sampai `8`, tepat setengahnya ($9!/2 = 181.440$ *state*) berada pada komponen yang terhubung dengan *goal state*.
- $E$: himpunan transisi gerakan sah antar-*state*. Karena pada seluruh $181.440$ *state* yang dapat dicapai posisi kotak kosong tersebar merata di 9 petak (masing-masing $181.440 / 9 = 20.160$ *state* per petak), jumlah total derajat simpul adalah $20.160 \times (4 \times 2 + 4 \times 3 + 1 \times 4) = 20.160 \times 24 = 483.840$, sehingga jumlah sisi tak berarah dalam satu komponen terhubung adalah $|E| = 483.840 / 2 = 241.920$ sisi.
- $c$: biaya tiap langkah pergeseran ubin yang bernilai seragam $1$.

## Bab 3. Perancangan Algoritma BFS dan Analisis Kompleksitas
**Penanggung Jawab: Harshanda Milani Amaliyah** (*Algorithm Design and Complexity Analysis*)

### 3.1 Konsep dan Cara Kerja Algoritma BFS
Breadth-First Search (BFS) adalah algoritma penelusuran graf yang memeriksa simpul lapis demi lapis (*level by level*) berdasarkan jarak langkah dari simpul awal. Seluruh *state* yang berjarak $d$ langkah dari *initial state* pasti diperiksa lebih dahulu sebelum ada *state* berjarak $d + 1$ yang diperiksa. Pada 8-Puzzle, graf ruang pencarian tidak dibangun seluruhnya di awal, melainkan dibangkitkan secara dinamis (*implicit graph*) setiap kali suatu *state* dikeluarkan dari antrian.

Urutan kerja BFS pada program adalah sebagai berikut:
1. Periksa kesamaan paritas inversi antara *initial state* dan *goal state*. Apabila paritasnya berbeda, susunan tidak *solvable* dan pencarian langsung dihentikan tanpa membuat antrian.
2. Masukkan *initial state* ke antrian `queue` dan catat pada kamus `parents` dengan nilai `None` sebagai penanda bahwa *state* awal telah ditemukan (*visited*) dan tidak memiliki induk.
3. Keluarkan (*dequeue*) satu *state* paling depan dari `queue` dan tambahkan penghitung *state* diperiksa.
4. Bandingkan *state* tersebut dengan *goal state*. Jika sama, telusuri balik kamus `parents` dari *goal* menuju *initial state* untuk menyusun urutan langkah solusi, lalu hentikan pencarian.
5. Jika belum sama dengan *goal*, bangkitkan seluruh tetangga sah dalam urutan `UP`, `DOWN`, `LEFT`, `RIGHT`. Setiap tetangga yang belum tercatat di `parents` disimpan induk beserta aksinya ke `parents`, kemudian dimasukkan ke bagian belakang `queue`.
6. Ulangi langkah 3 sampai 5 hingga *goal state* ditemukan atau `queue` habis.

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
 6  parent[start] <- NIL                  // sekaligus penanda visited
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
Antrian (*Queue*) bekerja dengan prinsip **FIFO (*First In, First Out*)**: *state* yang lebih dahulu masuk akan lebih dahulu dikeluarkan untuk diperiksa. Sifat FIFO inilah yang menjaga keterurutan kedalaman pada BFS, sebab seluruh tetangga berlapis $d + 1$ selalu diletakkan di belakang sisa *state* berlapis $d$ yang sudah mengantri. Apabila antrian FIFO diganti dengan tumpukan LIFO (*stack*), penelusuran berubah menjadi Depth-First Search (DFS) yang menukik ke satu cabang dalam dan tidak lagi menjamin ditemukannya langkah terpendek.

Program memakai `collections.deque` dari pustaka standar Python karena operasi `append` (*enqueue* di belakang) dan `popleft` (*dequeue* di depan) masing-masing berjalan dalam waktu konstan $O(1)$. Sebaliknya, pemanggilan `list.pop(0)` pada struktur `list` biasa memerlukan waktu $O(n)$ karena seluruh elemen sisa harus digeser satu indeks ke kiri. Antrian tersebut didampingi oleh struktur `dict` bernama `parents` yang memiliki waktu pencarian rata-rata $O(1)$ berkat mekanisme *hash table* atas kunci bertipe `tuple`. Pencatatan *state* ke `parents` dilakukan segera saat *state* pertama kali ditemukan (*on enqueue*), bukan saat dikeluarkan (*on dequeue*), sehingga satu *state* yang sama tidak pernah masuk dua kali ke dalam antrian.

**Tabel 1. Jejak isi queue pada lima iterasi pertama kasus K03 (`123046758`)**

| Iterasi | State Diambil (Dequeue) | State Baru ke Parents & Queue (Gerakan) | Isi Queue Setelah Iterasi (Depan ke Belakang) |
| :---: | :--- | :--- | :--- |
| 1 | `123046758` | `023146758` (U), `123746058` (D), `123406758` (R) | `023146758`, `123746058`, `123406758` |
| 2 | `023146758` | `203146758` (R) | `123746058`, `123406758`, `203146758` |
| 3 | `123746058` | `123746508` (R) | `123406758`, `203146758`, `123746508` |
| 4 | `123406758` | `103426758` (U), `123456708` (D), `123460758` (R) | `203146758`, `123746508`, `103426758`, `123456708`, `123460758` |
| 5 | `203146758` | `243106758` (D), `230146758` (R) | `123746508`, `103426758`, `123456708`, `123460758`, `243106758`, `230146758` |

*Keterangan:* `U = UP`, `D = DOWN`, `L = LEFT`, `R = RIGHT`. Pada iterasi ke-8, *state* `123456708` diambil dari antrian dan membangkitkan *goal state* `123456780` (langkah `RIGHT`) ke ujung belakang antrian. *Goal state* tersebut diambil dari antrian pada iterasi ke-17, tepat sama dengan nilai `state_diperiksa = 17` dan `state_ditemukan = 30` pada hasil eksekusi program untuk `K03`.

### 3.4 Analisis Kompleksitas Waktu dan Ruang
Misalkan parameter analisis didefinisikan sebagai berikut:
- $b$ (*branching factor*): faktor percabangan, yaitu banyaknya *state* tetangga yang dihasilkan dari satu *state*. Pada papan 3 x 3, nilai $b$ berkisar antara 2 hingga 4 dengan rata-rata derajat simpul $(4 \times 2 + 4 \times 3 + 1 \times 4) / 9 = 24 / 9 \approx 2,67$ (atau faktor percabangan baru efektif sekitar $1,67$ setelah dikurangi satu arah yang kembali ke *parent*).
- $d$ (*solution depth*): kedalaman atau jumlah langkah solusi terpendek dari *initial state* ke *goal state* (pada 8-Puzzle, $0 \le d \le 31$).
- $|V|$: jumlah *state* unik yang dicapai dalam graf pencarian, dengan batas atas $|V| \le 9!/2 = 181.440$.
- $|E|$: jumlah transisi antar-*state* dalam ruang yang dicapai, dengan batas atas $|E| \le 241.920$.

Berdasarkan parameter tersebut:
- **Kompleksitas Waktu:** Pada model pohon pencarian hingga kedalaman $d$ dengan pemeriksaan *goal* saat *dequeue*, jumlah simpul yang dibangkitkan dibatasi oleh $1 + b + b^2 + \dots + b^d = O(b^d)$ (atau $O(b^{d+1})$ untuk total tetangga yang sempat dimasukkan ke antrian pada lapis $d+1$ sebelum *goal* dikeluarkan). Karena program membuang setiap *state* berulang menggunakan kamus `parents`, setiap simpul masuk dan keluar antrian paling banyak satu kali serta setiap sisi diperiksa paling banyak dari kedua ujungnya. Oleh sebab itu, dalam model graf berhingga kompleksitas waktunya adalah $O(|V| + |E|)$. Untuk ukuran papan tetap $m = 9$ elemen, penyalinan dan perhitungan *hash* satu `tuple` membutuhkan waktu konstan $O(1)$.
- **Kompleksitas Ruang:** Kamus `parents` menyimpan seluruh *state* unik yang telah ditemukan dan `queue` menyimpan seluruh *state* pada batas terdalam (*frontier*), sehingga kebutuhan memorinya adalah $O(b^d)$ pada tahap awal penelusuran dan dibatasi dari atas oleh $O(|V|)$ pada ruang *state* penuh.

Apabila ukuran papan diperumum menjadi $m = k \times k$ petak, jumlah *state* yang dapat dicapai adalah $m!/2$ dan operasi penyalinan maupun *hashing* per *state* memerlukan $O(m)$, sehingga batas atas waktu dan ruang pada kasus terburuk tumbuh secara faktorial sebesar $O(m \cdot m!/2)$.

**Tabel 2. Kompleksitas waktu dan ruang tiap bagian program (ukuran papan umum $m$ petak dan khusus 8-Puzzle $m = 9$)**

| Bagian Program | Fungsi pada Kode | Waktu (Umum $m$) | Ruang (Umum $m$) | Pada 8-Puzzle ($m = 9$) |
| :--- | :--- | :--- | :--- | :--- |
| Validasi input | `validate_state` | $O(m \log m)$ | $O(m)$ | $O(1)$ konstan (9 elemen) |
| Cek *solvability* | `count_inversions`, `is_solvable` | $O(m^2)$ | $O(m)$ | $O(1)$ konstan (maks. 28 pasangan) |
| Pembangkitan tetangga 1 *state* | `find_blank`, `get_neighbors` | $O(m)$ | $O(m)$ | $O(1)$ konstan (maks. 4 tetangga) |
| Penelusuran utama BFS | `bfs` | $O(m(\lvert V \rvert + \lvert E \rvert))$ | $O(m \lvert V \rvert)$ | $O(\lvert V \rvert + \lvert E \rvert)$ waktu, $O(\lvert V \rvert)$ ruang |
| Rekonstruksi jalur solusi | `reconstruct_path` | $O(d)$ | $O(d)$ | Maksimal $d = 31$ langkah |

### 3.5 Sifat Completeness dan Optimality
- **Completeness (Kelengkapan):** Algoritma dikatakan *complete* apabila dijamin selalu menemukan solusi setiap kali solusi memang ada, serta berhenti dengan kepastian apabila solusi tidak ada. BFS memenuhi sifat *complete* pada 8-Puzzle karena faktor percabangan tiap *state* berhingga ($b \le 4$) dan jumlah total *state* berhingga ($181.440$). Pencatatan `parents` mencegah penelusuran terjebak dalam siklus, sehingga seluruh *state* pada jarak $0, 1, 2, \dots, d$ pasti selesai diperiksa dalam langkah berhingga.
- **Optimality (Keoptimalan):** BFS bersifat *optimal* dengan asumsi biaya setiap langkah bernilai positif dan seragam. Pada 8-Puzzle, setiap pergeseran satu ubin dihitung tepat 1 langkah. Karena antrian FIFO mengeksekusi *state* secara ketat menurut urutan jarak langkah tak-menurun ($0, 1, 2, \dots$), saat *goal state* pertama kali dikeluarkan dari antrian pada kedalaman $d$, tidak mungkin ada jalur lain yang mencapai *goal* dengan langkah kurang dari $d$. Apabila setiap ubin diberi bobot biaya berbeda, jaminan keoptimalan BFS tidak lagi berlaku dan harus digantikan oleh algoritma *Uniform-Cost Search* (Dijkstra) atau A*.

## Bab 4. Analisis Kelayakan dan Batasan (*Feasibility and Constraint Analysis*)
**Penanggung Jawab: Rafly Septian Ramadahan** (*Feasibility and Constraint Analysis*)

### 4.1 Batasan Permainan 8-Puzzle
Implementasi dan ruang pencarian 8-Puzzle tunduk pada tujuh batasan domain berikut:
1. Dimensi papan tetap 3 x 3 (9 petak) yang ditempati delapan ubin bernomor `1` sampai `8` dan tepat satu kotak kosong (`0`).
2. Setiap angka `0` sampai `8` wajib muncul tepat satu kali tanpa duplikasi maupun nilai di luar rentang.
3. Perpindahan hanya sah bagi ubin yang bertetangga langsung secara horizontal atau vertikal dengan kotak kosong; perpindahan diagonal atau lompatan tidak diizinkan.
4. Setiap satu gerakan hanya memindahkan satu ubin dan bernilai biaya seragam sebesar 1 langkah.
5. Pergeseran tidak boleh keluar dari batas indeks baris `0..2` dan kolom `0..2`, yang membatasi derajat percabangan menjadi 2 di sudut, 3 di tepi, dan 4 di tengah.
6. *Goal state* yang ditetapkan pada proyek ini adalah `123456780`, yaitu `(1, 2, 3, 4, 5, 6, 7, 8, 0)`.
7. Ruang permutasi 9 elemen terbagi menjadi dua kelas paritas yang saling terpisah, sehingga separuh dari seluruh kemungkinan susunan awal tidak dapat mencapai *goal state*.

### 4.2 Analisis Kondisi Puzzle yang Dapat Diselesaikan (*Solvability*)
**Inversi** adalah pasangan dua ubin bernomor $(a, b)$ dengan $a > b$ tetapi posisi $a$ muncul lebih dahulu daripada $b$ ketika papan dibaca baris demi baris dari kiri atas ke kanan bawah (kotak kosong `0` diabaikan). Pada papan berukuran lebar ganjil 3 x 3, suatu *initial state* dapat diselesaikan menuju *goal state* jika dan hanya jika paritas (genap atau ganjil) jumlah inversinya sama dengan paritas jumlah inversi *goal state*.

Karena *goal state* `123456780` terurut menaik sempurna (`1, 2, 3, 4, 5, 6, 7, 8`), jumlah inversinya adalah `0` (genap). Dengan demikian, suatu *initial state* pada proyek ini dapat diselesaikan jika dan hanya jika memiliki **jumlah inversi genap**. Pembuktian ketetapan paritasnya bertumpu pada dua jenis gerakan kotak kosong:
1. **Gerakan horizontal (`LEFT` atau `RIGHT`):** Kotak kosong hanya bertukar tempat dengan ubin di sebelah kiri atau kanannya pada baris yang sama. Urutan relatif kedelapan ubin bernomor ketika dibaca baris demi baris sama sekali tidak berubah, sehingga perubahan jumlah inversi adalah $\Delta I = 0$.
2. **Gerakan vertikal (`UP` atau `DOWN`):** Kotak kosong berpindah satu baris ke atas atau ke bawah, yang berarti satu ubin bernomor $x$ melompati tepat dua ubin bernomor lain ($y$ dan $z$) dalam urutan baca satu dimensi:
   - Jika $x$ lebih kecil dari keduanya atau lebih besar dari keduanya, dua pasangan inversi bertambah sekaligus atau berkurang sekaligus ($\Delta I = +2$ atau $\Delta I = -2$).
   - Jika nilai $x$ berada di antara $y$ dan $z$, satu inversi bertambah dan satu inversi hilang ($\Delta I = 0$).

Karena setiap gerakan sah hanya mengubah jumlah inversi sebesar $-2, 0,$ atau $+2$, paritas inversi tidak pernah berubah oleh rangkaian gerakan sepanjang apa pun. Sebaliknya, keterhubungan penuh atas seluruh susunan berinversi genap dibuktikan secara empiris pada kasus `K10`: penelusuran BFS yang dimulai dari *state* berinversi 24 berhasil menemukan tepat `181.440` *state*, sama persis dengan $9!/2$.

Perlu dicatat bahwa aturan paritas inversi murni ini berlaku khusus untuk papan berlebar ganjil ($3 \times 3, 5 \times 5$). Pada papan berlebar genap seperti 15-Puzzle ($4 \times 4$), gerakan vertikal melompati **tiga** ubin sehingga mengubah inversi sebesar $\pm 1$ atau $\pm 3$ (mengubah paritas); akibatnya uji *solvability* pada papan $4 \times 4$ harus menyertakan nomor baris kotak kosong selain jumlah inversi.

**Tabel 3. Contoh analisis solvability pada kasus uji proyek**

| Kasus | Initial State | Daftar Pasangan atau Jumlah Inversi | Paritas | Kesimpulan Program |
| :---: | :--- | :--- | :---: | :--- |
| `K03` | `123046758` | `(6,5)` dan `(7,5)` = **2 inversi** | Genap | *Solvable*, selesai dalam 3 langkah |
| `K10` | `867254301` | **24 inversi** | Genap | *Solvable*, selesai dalam 31 langkah (terjauh) |
| `K11` | `123456870` | Hanya pasangan `(8,7)` = **1 inversi** | Ganjil | Tidak *solvable*, dihentikan sebelum BFS (`state_diperiksa = 0`) |

### 4.3 Analisis Kebutuhan Memori BFS
Keterbatasan paling kritis dari algoritma BFS bukanlah waktu per operasi, melainkan konsumsi memori. Berbeda dengan Depth-First Search yang hanya perlu menyimpan jalur aktif sepanjang $O(d)$, BFS wajib menahan seluruh *state* pada kamus `parents` serta seluruh *frontier* pada `queue` secara bersamaan di dalam RAM.

**Tabel 4. Pertumbuhan memori puncak dan ukuran struktur data BFS dari kedalaman 0 hingga 31**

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

Dari kedalaman 0 hingga 31 langkah, alokasi memori puncak naik dari `1,42 KB` menjadi `43.787,99 KB` (`42,76 MB`). Pada kasus terburuk `K10`, seluruh `181.440` *state* dalam ruang pencarian ditemukan, sehingga rata-rata biaya memori per *state* pada objek Python (`tuple` 9 elemen, entri *hash table* `dict`, dan tuple `(parent, action)`) adalah sekitar `247,1 byte`. Data kolom `Queue Puncak` menunjukkan bahwa antrian pada `K10` paling banyak menampung `25.134` *state* (`13,85%` dari total *state* ditemukan). Artinya, mayoritas mutlak memori BFS dihabiskan oleh tabel `parents` (*visited*), bukan oleh antrian aktif.

Sebagai pembanding skala, permainan **15-Puzzle** (papan 4 x 4) memiliki $16!/2 \approx 1,046 \times 10^{13}$ *state* yang dapat dicapai. Dengan kebutuhan sekitar 247 byte per *state*, kasus terburuk BFS murni pada 15-Puzzle akan membutuhkan memori sekitar **2,58 petabyte**, melampaui kapasitas RAM komputer modern mana pun.

### 4.4 Kelebihan dan Kekurangan BFS pada 8-Puzzle
**Tabel 5. Evaluasi kelebihan dan kekurangan BFS pada persoalan 8-Puzzle**

| Kelebihan | Kekurangan |
| :--- | :--- |
| Dijamin menemukan solusi apabila susunan awal *solvable* (*complete*). | Konsumsi memori tumbuh sebanding dengan seluruh *state* yang ditemukan ($O(\lvert V \rvert)$). |
| Dijamin menghasilkan jumlah langkah paling sedikit (*optimal*) karena biaya tiap geseran seragam bernilai 1. | Termasuk *uninformed search*: tidak memakai informasi kedekatan ubin terhadap posisi tujuan. |
| Struktur algoritma sederhana, deterministik, serta mudah diuji kebenarannya per komponen. | Memeriksa seluruh arah cabang secara merata sehingga banyak mengeksplorasi *state* yang menjauhi *goal*. |
| Tidak bergantung pada perancangan fungsi heuristik. | Tidak dapat diskalakan ke ukuran papan lebih besar seperti 15-Puzzle ($4 \times 4$) atau 24-Puzzle ($5 \times 5$). |

### 4.5 Kelayakan BFS dalam Menyelesaikan 8-Puzzle
Berdasarkan analisis batasan dan pengukuran aktual, algoritma BFS dinilai **layak dan efektif** untuk menyelesaikan 8-Puzzle berukuran 3 x 3 dengan tiga alasan terukur:
1. Batas atas ruang pencarian 8-Puzzle tergolong kecil bagi memori komputer masa kini, yaitu maksimal `181.440` *state*.
2. Kasus dengan langkah solusi terjauh di seluruh ruang 8-Puzzle (`K10`, kedalaman maksimum *God's Number* $d = 31$) selesai dalam waktu median `263,658 ms` (kurang dari 0,27 detik) dengan puncak alokasi memori Python `42,76 MB`.
3. Penggabungan uji paritas inversi $O(1)$ sebelum BFS menutup kelemahan pada kasus tidak *solvable* (`K11`) dalam `0,006 ms` tanpa perlu menghabiskan memori untuk memeriksa `181.440` *state* di komponen yang salah.

Sebaliknya, kelayakan ini berhenti pada ukuran 3 x 3. Untuk papan 4 x 4 ke atas, pendekatan yang layak adalah pencarian terinformasi seperti **A*** atau **IDA*** (*Iterative Deepening A**) dengan heuristik *Manhattan distance* maupun *linear conflict*, atau **Bidirectional BFS** apabila memori masih mencukupi untuk mempertemukan dua setengah kedalaman $O(b^{d/2})$.

## Bab 5. Implementasi Program BFS dalam Python
**Penanggung Jawab: Abdul Malik Hakim** (Koordinator, *Python Implementation and Testing*)

### 5.1 Arsitektur Program dan Pemilihan Pustaka Standar
Program diimplementasikan secara mandiri di dalam berkas `bfs_8puzzle.py` menggunakan pustaka standar Python (*Python Standard Library*) tanpa pustaka pencari jalur eksternal. Modul standar yang dipakai dibatasi pada struktur data antrian (`collections.deque`), pengukuran kinerja (`time.perf_counter`, `tracemalloc`, `statistics`), pencatatan keluaran (`csv`, `os`, `platform`, `sys`, `datetime`), dan antarmuka baris perintah (`argparse`). Fungsi `write_charts` ditempatkan dengan impor `matplotlib` secara opsional (`try ... except ImportError`) sehingga solver utama tetap berjalan murni di lingkungan standar Python mana pun tanpa ketergantungan pustaka eksternal.

### 5.2 Rincian Implementasi Komponen Inti BFS
Seluruh komponen wajib pada spesifikasi proyek dipetakan ke fungsi-fungsi terpisah agar mudah diuji secara unit:

1. **Representasi dan Validasi State (`GOAL_STATE`, `validate_state`)**
   Konfigurasi papan disimpan sebagai `tuple` 9 bilangan bulat, misalnya `GOAL_STATE = (1, 2, 3, 4, 5, 6, 7, 8, 0)`. Pemilihan tipe `tuple` bersifat krusial karena objek `tuple` bersifat *immutable* dan *hashable*, sehingga dapat dijadikan kunci langsung di dalam `dict` Python tanpa konversi string tambahan. Fungsi `validate_state` menolak masukan yang bukan `tuple`, panjangnya bukan 9, memuat tipe `bool` (karena di Python `bool` adalah turunan `int`), atau tidak memuat tepat himpunan angka `0..8`.

2. **Pemeriksaan Solvability (`count_inversions`, `is_solvable`)**
   Fungsi `count_inversions` menyaring angka `0` lalu menghitung jumlah pasangan indeks $(i, j)$ dengan $i < j$ dan `tiles[i] > tiles[j]`. Fungsi `is_solvable(state, goal)` membandingkan sisa bagi 2 (`% 2`) dari inversi *initial state* dan *goal state*. Pemeriksaan ini diletakkan di awal `bfs()` sebelum alokasi antrian.

3. **Penentuan Posisi Kosong dan Pembangkitan Tetangga (`find_blank`, `get_neighbors`)**
   Fungsi `find_blank` memanfaatkan `divmod(state.index(0), 3)` untuk mengubah indeks satu dimensi kotak kosong menjadi pasangan `(baris, kolom)` dalam satu operasi. Fungsi `get_neighbors` mencoba empat vektor perpindahan pada konstanta `MOVES` (`UP`, `DOWN`, `LEFT`, `RIGHT`), memeriksa batas `0 <= nr < 3` dan `0 <= nc < 3`, menyalin `tuple` ke `list` sementara untuk menukar elemen kotak kosong dengan ubin sasaran, lalu mengembalikannya sebagai pasangan `(action, tuple(new_state))`.

4. **Penelusuran Utama BFS dan Penggabungan Struktur Visited-Parent (`bfs`)**
   Daripada memelihara dua struktur terpisah (`set` untuk *visited* dan `dict` untuk *parent*) yang menggandakan konsumsi memori *hash table*, fungsi `bfs` menyatukan keduanya ke dalam satu kamus `parents = {start: None}`. Sebuah *state* `nxt` belum pernah dikunjungi jika dan hanya jika `nxt not in parents`. Saat tetangga baru ditemukan, program langsung menyimpan `parents[nxt] = (state, action)` dan memasukkannya ke `queue.append(nxt)`. Selama perulangan berlangsung, fungsi juga mencatat tiga metrik ruang pencarian:
   - `states_examined`: jumlah *state* yang dikeluarkan dari depan antrian (`queue.popleft()`) dan diuji terhadap *goal*.
   - `states_discovered`: jumlah total *state* unik yang masuk ke kamus `parents` (`len(parents)`).
   - `max_queue_size`: jumlah elemen terbanyak yang pernah berada di dalam `queue` pada satu saat.

```python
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
```

5. **Rekonstruksi Jalur Solusi (`reconstruct_path`)**
   Ketika `state == goal` terpenuhi, `reconstruct_path(parents, state)` merunut mundur dari `goal` melalui pasangan `(prev, action) = parents[current]` hingga mencapai `parents[start] is None`, kemudian membalik daftar `actions` dan `states` agar berurutan dari *initial state* menuju *goal state*.

6. **Pemisahan Pengukuran Waktu dan Memori (`run_experiment`)**
   Mengaktifkan `tracemalloc` selama pengukuran waktu akan memperlambat eksekusi Python secara signifikan karena setiap alokasi objek disadap oleh pelacak memori. Oleh sebab itu, `run_experiment` menjalankan `bfs(start, goal)` sebanyak 5 kali terlebih dahulu menggunakan `time.perf_counter()` tanpa `tracemalloc` dan mengambil nilai **median** untuk meredam fluktuasi penjadwalan sistem operasi. Setelah pengukuran waktu selesai, `bfs(start, goal)` dijalankan satu kali lagi secara terpisah di dalam blok `tracemalloc.start()` hingga `tracemalloc.get_traced_memory()` guna memperoleh puncak memori murni dalam satuan kilobyte (KB).

### 5.3 Verifikasi Kebenaran dengan Unit Test dan Bukti Eksekusi
Kebenaran implementasi diuji secara otomatis melalui 16 *unit test* pada `test_bfs_8puzzle.py` menggunakan kerangka `unittest`. Pengujian mencakup penolakan input cacat (termasuk tipe `list`, panjang kurang, duplikasi angka, string, dan `bool`), akurasi koordinat kotak kosong, jumlah tetangga di sudut/tepi/tengah, perhitungan inversi, pengujian kasus `start == goal` (0 langkah), pembuktian ulang bahwa urutan aksi yang dihasilkan BFS benar-benar mengantarkan *initial state* tepat ke `GOAL_STATE` pada seluruh kedalaman uji hingga 31 langkah (`K10`), serta pengujian ekspor CSV, log, dan parser argumen `--demo` (termasuk dukungan simbol `_` sebagai pengganti `0`).

Berikut adalah bukti keluaran langsung program pada mode demonstrasi kasus `K03` (`123046758`) dan kasus tidak *solvable* `K11` (`123456870`):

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

## Bab 6. Konfigurasi Eksperimen, Hasil Pengujian, dan Pembahasan
**Penanggung Jawab: Abdul Malik Hakim** (*Experimental Evaluation and Documentation*)

### 6.1 Lingkungan Pengujian dan Prosedur Reproduksibilitas
Seluruh data eksperimen pada bab ini diperoleh dari eksekusi langsung program `bfs_8puzzle.py` pada satu perangkat uji yang sama agar perbandingan antarkasus bebas dari bias perbedaan perangkat keras:
- **Sistem Operasi:** `Windows-11-10.0.26300-SP0`
- **Prosesor:** `Intel64 Family 6 Model 154 Stepping 3, GenuineIntel, 16 core logis`
- **Interpreter Python:** `3.13.7 (CPython)`
- **Waktu Eksekusi Pengujian:** `2026-12-22T21:44:35` hingga `2026-12-22T21:44:42`
- **Prosedur Pengulangan:** Setiap kasus dijalankan 5 kali berturut-turut memakai `time.perf_counter()` untuk mencatat waktu median beserta rentang minimum-maksimumnya (dalam milidetik), dilanjutkan 1 eksekusi terpisah memakai `tracemalloc` untuk mencatat puncak memori objek Python (dalam kilobyte). Seluruh pengujian beserta grafik dapat diulang secara identik melalui satu perintah `python bfs_8puzzle.py`.

### 6.2 Rancangan Konfigurasi Kasus Uji (`K01` sampai `K11`)
Alih-alih melabeli kasus sebagai mudah atau sulit berdasarkan perkiraan subjektif, kelompok menyusun 11 konfigurasi uji yang mencakup rentang kedalaman solusi optimal secara terukur dari $d = 0$ sampai batas diameter maksimum ruang 8-Puzzle (*God's Number* $d = 31$), ditambah satu konfigurasi tidak *solvable*:
1. **Jarak sangat dekat (`K01` sampai `K04`, $d \in \\{0, 1, 3, 6\\}$):** Menguji perilaku dasar saat *initial state* sudah sama dengan *goal* (`K01`), hanya terpaut satu geseran (`K02`), contoh acuan pemodelan 3 langkah (`K03`), dan percabangan awal 6 langkah (`K04`).
2. **Jarak menengah (`K05` sampai `K07`, $d \in \\{10, 14, 18\\}$):** Mengamati fase transisi ketika jumlah *state* mulai tumbuh dari ratusan (`956` *state* pada `K05`) menjadi puluhan ribu (`30.897` *state* pada `K07`).
3. **Jarak jauh hingga kasus terburuk (`K08` sampai `K10`, $d \in \\{22, 26, 31\\}$):** Menguji ketahanan waktu dan memori BFS ketika pencarian menyapu sebagian besar hingga seluruh komponen ruang *state* (`K10 = 867254301` merupakan salah satu konfigurasi dengan jarak solusi terjauh 31 langkah terhadap `123456780`).
4. **Kasus tidak *solvable* (`K11`, `123456870`):** Mempertukarkan dua ubin terakhir `7` dan `8` sehingga menghasilkan 1 inversi (ganjil) untuk memverifikasi penanganan kasus tanpa solusi.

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

*Catatan:* Kolom `Byte / State` dihitung dari `(Memori Puncak KB x 1024) / State Ditemukan`. Pada kasus `K01` sampai `K04`, angka per *state* tampak lebih tinggi karena kapasitas minimum awal (*base allocation*) struktur `dict` dan `deque` di CPython mendominasi ketika jumlah *state* masih di bawah 100. Mulai `K06` hingga `K10`, rasio memori konvergen secara stabil di kisaran `166` hingga `247` byte per *state*.

### 6.4 Visualisasi Grafik Hasil Eksperimen

![Grafik pertumbuhan jumlah state terhadap kedalaman solusi](output/grafik_state_vs_langkah.png)
*Gambar 2. Pertumbuhan jumlah state ditemukan, state diperiksa, dan ukuran puncak queue terhadap kedalaman solusi optimal $d$ pada skala linear (kiri) dan skala logaritmik $\log_{10}$ (kanan).*

![Grafik waktu eksekusi median dan memori puncak BFS](output/grafik_waktu_dan_memori.png)
*Gambar 3. Waktu eksekusi median dalam milidetik (kiri) serta puncak alokasi memori `tracemalloc` dalam megabyte/kilobyte (kanan) untuk kesepuluh kasus solvable `K01` sampai `K10`.*

### 6.5 Pembahasan Hasil Pengujian BFS
Berdasarkan Tabel 6 serta Gambar 2 dan Gambar 3, terdapat empat temuan empiris utama mengenai perilaku BFS pada 8-Puzzle:

1. **Dua Rezime Pertumbuhan: Ledakan Eksponensial ($d \le 18$) dan Saturasi Ruang State ($d \ge 22$)**
   Pada panel logaritmik Gambar 2B, kurva *state* ditemukan membentuk garis menanjak yang nyaris lurus dari $d = 1$ (`8` *state*) hingga $d = 14$ (`9.021` *state*) dan $d = 18$ (`30.897` *state*). Pada rentang ini, faktor percabangan efektif rata-rata berkisar sekitar $(30.897)^{1/18} \approx 1,78$ kali lipat setiap penambahan satu langkah kedalaman, selaras dengan batas teoretis $O(b^d)$ setelah pemangkasan *state* induk. Namun, mulai $d = 22$ (`K08`, `114.876` *state* ditemukan atau `63,31%` dari ruang *solvable*) hingga $d = 26$ (`K09`, `174.134` *state* atau `95,97%`) dan $d = 31$ (`K10`, `181.440` *state* atau `100%`), kemiringan kurva melandai tajam menuju garis batas `181.440`. Pelandaian ini terjadi karena ruang papan 3 x 3 tertutup dan berhingga: pada kedalaman tinggi, sebagian besar tetangga yang dibangkitkan ternyata sudah pernah dikunjungi pada lapis sebelumnya.

2. **Perilaku Puncak Antrian (*Frontier*) Dibandingkan Kamus Visited**
   Ukuran puncak `queue` meningkat pesat hingga mencapai `23.976` *state* pada `K08` ($d = 22$), lalu tertahan di `24.053` pada `K09` ($d = 26$) dan `25.134` pada `K10` ($d = 31$). Fenomena ini mencerminkan bentuk struktur tingkat (*level width*) graf 8-Puzzle yang menggelembung paling lebar di kedalaman sekitar 20 sampai 24 langkah, kemudian menyempit kembali ketika mendekati kedalaman maksimum 31. Sekalipun `queue` berhenti membesar di kisaran 25 ribu elemen, kamus `parents` terus menumpuk hingga `181.440` elemen, menegaskan bahwa struktur penanda *visited* merupakan penyumbang terbesar kebutuhan memori BFS.

3. **Korelasi Linier Waktu dan Memori terhadap Jumlah State, Bukan terhadap Jumlah Inversi**
   Waktu eksekusi median bergerak sebanding dengan jumlah *state* diperiksa: dari `8,306 ms` untuk `5.961` *state* pada `K06`, naik menjadi `140,978 ms` untuk `94.146` *state* pada `K08`, dan `263,658 ms` untuk `181.439` *state* pada `K10` (sekitar `1,45` mikrodetik per *state* diperiksa). Sebaliknya, jumlah inversi **tidak** dapat dijadikan pengukur kedalaman langkah solusi:
   - Kasus `K04` dan `K05` sama-sama memiliki **8 inversi**, tetapi `K04` selesai dalam 6 langkah (`53` *state* diperiksa) sedangkan `K05` membutuhkan 10 langkah (`599` *state* diperiksa, lebih dari 11 kali lipat).
   - Kasus `K06` memiliki **12 inversi** dan selesai dalam 14 langkah (`5.961` *state*), sementara `K07` hanya memiliki **10 inversi** tetapi justru membutuhkan 18 langkah (`20.827` *state*, 3,5 kali lebih banyak).
   - Kasus `K08` dan `K09` sama-sama memiliki **16 inversi**, namun langkah optimalnya terpaut dari 22 menjadi 26 langkah dan waktu eksekusinya meningkat dari `140,978 ms` menjadi `239,044 ms`.
   Data ini membuktikan bahwa jumlah inversi hanya menentukan *paritas ketercapaian* (*genap* vs *ganjil*), bukan jarak langkah sebenarnya ke *goal*.

4. **Penghematan Komputasi pada Kasus Tidak Solvable (`K11`)**
   Pada `K11` (`123456870`, 1 inversi), uji paritas inversi mengenali ketidakmungkinan solusi dalam waktu median `0,006 ms` dengan memori `0,41 KB` dan `0` *state* diperiksa. Apabila program tidak memasang uji paritas inversi di awal, BFS harus menghabiskan seluruh `181.440` *state* pada komponen ganjil hingga antrian kosong, yang berarti membuang sekitar `264 ms` waktu prosesor dan `42,76 MB` memori untuk hasil akhir yang tetap tidak memiliki solusi.

## Bab 7. Kesimpulan dan Saran

### 7.1 Kesimpulan
1. Persoalan 8-Puzzle berhasil dimodelkan sebagai graf ruang *state* tak berarah berhingga dengan representasi `tuple` 9 elemen, empat aksi perpindahan kotak kosong (`UP`, `DOWN`, `LEFT`, `RIGHT`), derajat percabangan 2 sampai 4 (rata-rata $2,67$), serta ukuran komponen *solvable* sebesar $9!/2 = 181.440$ *state* dan $241.920$ sisi.
2. Perancangan BFS menggunakan antrian FIFO (`collections.deque`) berkecepatan $O(1)$ dan kamus tunggal `parents` sebagai penggabung penanda *visited* serta penunjuk induk menjamin sifat *complete* dan *optimal* (jumlah langkah terpendek) dengan kompleksitas waktu $O(|V| + |E|)$ dan ruang $O(|V|)$.
3. Implementasi mandiri dalam Python Standard Library berhasil diverifikasi melalui 16 *unit test* otomatis dan mampu menyelesaikan seluruh konfigurasi *solvable* (`K01` hingga `K10`, kedalaman 0 sampai 31 langkah) secara eksak tanpa kesalahan jalur.
4. Uji *solvability* berbasis paritas jumlah inversi terbukti memangkas pemeriksaan kasus tidak *solvable* (`K11`) menjadi `0` *state* diperiksa dalam waktu `0,006 ms` dan memori `0,41 KB`.
5. Evaluasi empiris menunjukkan bahwa pada kasus terjauh 31 langkah (`K10`), BFS memeriksa `181.439` *state*, menemukan seluruh `181.440` *state* *solvable*, mencatat antrian puncak `25.134` *state*, selesai dalam waktu median `263,658 ms`, dan memakai puncak memori objek Python `43.787,99 KB` (`42,76 MB`). Angka ini membuktikan BFS sangat layak untuk 8-Puzzle (3 x 3), tetapi tidak layak untuk ukuran papan lebih besar seperti 15-Puzzle karena pertumbuhan ruang faktorial $O(m \cdot m!/2)$.

### 7.2 Saran Pengembangan
1. Untuk menekan jumlah *state* yang diperiksa pada 8-Puzzle tanpa kehilangan jaminan solusi terpendek, penelusuran dapat dikembangkan menjadi **Bidirectional BFS** dari *initial state* dan *goal state* secara serempak, atau beralih ke algoritma **A*** dengan heuristik *Manhattan distance* yang bersifat *admissible*.
2. Untuk perluasan ke papan 4 x 4 (15-Puzzle), struktur penyimpanan perlu diganti ke algoritma hemat memori seperti **IDA*** (*Iterative Deepening A**) serta fungsi `is_solvable` wajib diperluas agar memperhitungkan posisi baris kotak kosong pada papan berlebar genap.

---

## Bab 8. Dokumentasi Presentasi dan Panduan Demonstrasi

Dokumen ini disusun oleh **Abdul Malik Hakim** (Bagian 5: Dokumentasi Presentasi & Evaluasi Eksperimen) sebagai panduan susunan *slide*, pembagian bicara seluruh anggota, skenario demonstrasi langsung (*live demo*), dan ringkasan angka kunci saat sesi tanya jawab dosen.

---

### 8.1 Urutan Slide dan Pembagian Bicara Anggota

#### Slide 1: Judul Proyek dan Identitas Kelompok
- **Pembicara:** Abdul Malik Hakim (Koordinator)
- **Poin Slide:**
  - Judul: *Analysis of Breadth-First Search (BFS) for the 8-Puzzle Problem*
  - Pilihan algoritma: fokus mendalam pada satu algoritma (*uninformed search*: BFS) dalam bahasa Python sesuai arahan konsultasi.
  - Anggota: Abdul Malik Hakim (Implementasi, Pengujian & Evaluasi Eksperimen), Adelia Ningsih (Pemodelan Masalah), Harshanda Milani Amaliyah (Desain BFS & Kompleksitas), Rafly Septian Ramadahan (Analisis *Constraint* & Kelayakan).

#### Slide 2: Analisis Masalah dan Pemodelan 8-Puzzle
- **Pembicara:** Adelia Ningsih
- **Poin Slide:**
  - Papan 3 x 3 berisi ubin `1..8` dan kotak kosong `0`; tujuan mencapai `1 2 3 / 4 5 6 / 7 8 0`.
  - Representasi *state*: `tuple` 9 angka satu dimensi, contoh `K03 = (1, 2, 3, 0, 4, 6, 7, 5, 8)`.
  - Aturan gerak kotak kosong (`UP`, `DOWN`, `LEFT`, `RIGHT`): 2 cabang di sudut, 3 di tepi, 4 di tengah.
  - Ukuran ruang pencarian: dari $9! = 362.880$ susunan, hanya $9!/2 = 181.440$ *state* dan $241.920$ transisi yang terhubung dengan *goal*.
  - Visual pendukung: tampilkan `output/grafik_demo_k03.png` (3 langkah: `RIGHT`, `DOWN`, `RIGHT`).

#### Slide 3: Cara Kerja BFS, Struktur Data Queue, dan Kompleksitas
- **Pembicara:** Harshanda Milani Amaliyah
- **Poin Slide:**
  - Prinsip BFS: penelusuran lapis demi lapis ($d = 0, 1, 2, \dots$) memakai antrian FIFO (`collections.deque`, *enqueue* dan *dequeue* $O(1)$).
  - Pencegahan siklus: kamus `parents` mencatat *state* segera saat ditemukan (*on enqueue*), merangkap sebagai *visited* $O(1)$ dan penunjuk jalur mundur.
  - Kompleksitas: waktu $O(b^d)$ pada pohon atau $O(|V| + |E|)$ pada graf berhingga; ruang $O(b^d)$ hingga $O(|V|)$, dengan $b \in [2, 4]$ (rata-rata $2,67$) dan $0 \le d \le 31$.
  - Jaminan *Complete* (percabangan dan ruang berhingga) dan *Optimal* (biaya tiap langkah seragam bernilai 1).

#### Slide 4: Implementasi Mandiri Python & Demonstrasi Program
- **Pembicara:** Abdul Malik Hakim
- **Poin Slide:**
  - 100% Python Standard Library (`collections.deque`, `time.perf_counter`, `tracemalloc`, `unittest`), tanpa *library* solver eksternal.
  - Pemisahan pengukuran waktu (median 5 ulangan tanpa `tracemalloc`) dan pengukuran memori puncak (`tracemalloc` pada eksekusi terpisah) agar data waktu tidak terdistorsi *overhead* pelacak memori.
  - Teruji dengan 16 *unit test* otomatis.
- **Perintah Demonstrasi Live di Terminal:**
  1. Jalankan *unit test*:
     ```bash
     python -m unittest -v
     ```
  2. Demonstrasi kasus *solvable* `K03` (3 langkah):
     ```bash
     python bfs_8puzzle.py --demo 123046758
     ```
  3. Demonstrasi kasus tidak *solvable* `K11` (berhenti instan lewat paritas inversi):
     ```bash
     python bfs_8puzzle.py --demo 123456870
     ```

#### Slide 5: Analisis Constraint, Solvability, dan Kebutuhan Memori
- **Pembicara:** Rafly Septian Ramadahan
- **Poin Slide:**
  - Syarat *solvable* papan 3 x 3: jumlah inversi wajib **genap** (sama dengan *goal* `123456780` yang memiliki 0 inversi), sebab gerak horizontal mengubah inversi sebesar $0$ dan gerak vertikal melompati 2 ubin sehingga mengubah inversi sebesar $-2, 0,$ atau $+2$.
  - Kendala utama BFS adalah memori: pada kasus terjauh `K10` ($d = 31$), kamus `parents` menyimpan seluruh `181.440` *state* dengan puncak memori `43.787,99 KB` (`42,76 MB`, ~`247,1 byte/state`), sedangkan puncak `queue` `25.134` *state*.
  - Layak untuk 8-Puzzle (`< 0,27` detik dan `< 43` MB), tetapi tidak layak untuk 15-Puzzle ($16!/2 \approx 1,046 \times 10^{13}$ *state* $\approx 2,58$ petabyte).

#### Slide 6: Evaluasi Eksperimen (Tabel & Grafik K01 s.d. K11) dan Kesimpulan
- **Pembicara:** Abdul Malik Hakim
- **Poin Slide:**
  - Tampilkan Tabel 6 serta dua grafik utama: `grafik_state_vs_langkah.png` dan `grafik_waktu_dan_memori.png`.
  - Soroti dua fase kurva: pertumbuhan eksponensial tajam hingga $d = 18$ (`30.897` *state*), diikuti saturasi ruang *state* pada $d = 22..31$ mendekati batas `181.440`.
  - Buktikan dari data bahwa jumlah inversi tidak sama dengan jarak langkah (`K06` memiliki 12 inversi = 14 langkah, sedangkan `K07` memiliki 10 inversi = 18 langkah).
  - Penghematan cek inversi pada `K11`: selesai dalam `0,006 ms` dengan `0` *state* diperiksa, menghemat penelusuran sia-sia 181.440 *state*.
  - Kesimpulan akhir dan rekomendasi pengembangan ke A* / IDA* / Bidirectional BFS.

---

### 8.2 Ringkasan Angka Kunci untuk Sesi Tanya Jawab Dosen
- **Mengapa memakai `tuple` dan bukan `list` untuk menyimpan *state*?**
  Karena `tuple` bersifat *immutable* dan *hashable*, sehingga dapat langsung dijadikan kunci pada `dict` `parents` dengan waktu akses rata-rata $O(1)$. Tipe `list` bersifat *mutable* sehingga tidak dapat di-*hash*.
- **Mengapa memakai `collections.deque` dan bukan `list` untuk *Queue*?**
  `deque.popleft()` berjalan dalam $O(1)$, sedangkan `list.pop(0)` berjalan dalam $O(n)$ karena harus menggeser seluruh elemen tersisa di memori.
- **Mengapa pada kasus `K10` ($d = 31$) jumlah *state* ditemukan `181.440` tetapi *state* diperiksa `181.439`?**
  Karena pada `K10`, hanya terdapat satu *state* lain di kedalaman 31 selain `GOAL_STATE`. Saat `GOAL_STATE` dikeluarkan dan diperiksa pada urutan ke-`181.439`, pencarian langsung berhenti sehingga 1 *state* terakhir yang masih tersisa di dalam `queue` tidak perlu lagi dikeluarkan.
- **Mengapa pengecekan `nxt not in parents` dilakukan saat *enqueue* (sebelum masuk `queue`), bukan saat *dequeue*?**
  Jika ditandai baru saat *dequeue*, satu *state* yang sama dapat dimasukkan berkali-kali ke `queue` oleh beberapa tetangga berbeda pada lapis yang sama, yang membengkakkan ukuran antrian dan memperlambat eksekusi.
