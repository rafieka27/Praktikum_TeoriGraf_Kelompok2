# Tugas Praktikum Teori Graf

Repositori ini berisi implementasi program untuk menyelesaikan dua permasalahan dalam mata kuliah **Teori Graf** (Kelompok 2 - Kelas C):

1. **Largest Monotonically Increasing Subsequence (LMIS)**

2. **The Knight's Tour**

## 1. Largest Monotonically Increasing Subsequence (`lmis.py`)

### Deskripsi Masalah & Algoritma

Diberikan sebuah deret bilangan (array), permasalahan *Largest Monotonically Increasing Subsequence* (sering disebut *Longest Increasing Subsequence* / LIS) bertujuan mencari panjang maksimum serta elemen-elemen dari subsekuens yang nilainya selalu meningkat secara monoton ($a_{i_1} < a_{i_2} < \dots < a_{i_k}$ dengan $i_1 < i_2 < \dots < i_k$).

Program ini menggabungkan **Dynamic Programming** dan **Binary Search** (`bisect_left`) untuk mencapai kompleksitas waktu $O(N \log N)$ dan kompleksitas ruang $O(N)$.

### Bedah Lengkap Fungsi (`lmis.py`)

#### 1. `longest_increasing_subsequence(arr)`

Fungsi inti yang bertanggung jawab mencari panjang maksimum sekaligus merekonstruksi urutan elemen subsekuens meningkat terpanjang.

* **Parameter:**

  * `arr` (`list[int]`): Array berisi deret bilangan bulat yang akan dicari subsekuens meningkat terpanjangnya.

* **Nilai Kembalian (`return`):**

  * Tuple `(int, list[int])` yang berisi panjang subsekuens terpanjang dan list elemen-elemen pembentuk subsekuens tersebut.

* **Variabel Internal & Alur Logika:**

  1. **Pengecekan Awal:** Jika `arr` kosong (`if not arr`), fungsi langsung mengembalikan `(0, [])`.

  2. **Inisialisasi Struktur Data:**

     * `tails`: List yang menyimpan nilai elemen terkecil yang dapat mengakhiri subsekuens meningkat dengan panjang `idx + 1`. Array ini selalu dalam kondisi terurut menaik.

     * `tails_indices`: Menyimpan indeks asli (dari array `arr`) untuk setiap elemen yang berada di `tails`.

     * `prev_indices`: Array berukuran $N$ yang diinisialisasi dengan `-1`. Berfungsi sebagai *pointer* untuk melacak indeks elemen pendahulu (*predecessor*) dalam subsekuens.

  3. **Iterasi & Pencarian Biner (`for i, x in enumerate(arr)`):**

     * `idx = bisect_left(tails, x)`: Mencari posisi indeks paling kiri di `tails` di mana nilai `x` dapat disisipkan tanpa merusak urutan.

     * Jika `idx == len(tails)`, artinya `x` lebih besar dari semua elemen di `tails`. Elemen `x` ditambahkan ke akhir `tails` (memperpanjang subsekuens terpanjang saat ini) dan indeks `i` disimpan di `tails_indices`.

     * Jika tidak, `tails[idx]` dan `tails_indices[idx]` diperbarui dengan `x` dan `i`. Ini menjaga agar nilai akhir subsekuens tetap sekecil mungkin sehingga peluang memperpanjang subsekuens di iterasi berikutnya semakin besar.

     * Jika `idx > 0`, `prev_indices[i]` dicatat menunjuk ke `tails_indices[idx - 1]` (elemen tepat sebelum `x` pada subsekuens).

  4. **Rekonstruksi Subsekuens (*Backtracking*):**

     * Dimulai dari `curr = tails_indices[-1]` (indeks elemen terakhir dari subsekuens terpanjang), perulangan `while curr != -1` menelusuri mundur menggunakan `prev_indices` dan memasukkan `arr[curr]` ke dalam `lis_sequence`.

     * `lis_sequence.reverse()` membalik urutan karena penelusuran dilakukan dari belakang ke depan.

#### 2. `get_valid_int(prompt="> ", min_val=None)`

Fungsi utilitas untuk memvalidasi masukan pengguna agar program tidak mengalami *crash* akibat kesalahan tipe data (*input handling*).

* **Parameter:**

  * `prompt` (`str`): Teks penanda input yang ditampilkan di terminal (default `"> "`).

  * `min_val` (`int | None`): Batas nilai minimum yang diperbolehkan (opsional).

* **Nilai Kembalian (`return`):**

  * `int`: Bilangan bulat valid yang telah lolos pengecekan.

* **Alur Logika:**

  * Menggunakan perulangan tak terbatas (`while True`) dengan blok `try-except ValueError`.

  * Mengonversi input string ke integer (`int(input(prompt))`). Jika gagal, pesan kesalahan dicetak dan pengguna diminta mengulang.

  * Jika `min_val` ditentukan dan `value < min_val`, program menolak input tersebut dan meminta angka yang memenuhi syarat.

#### 3. `header()`

Fungsi untuk menampilkan informasi identitas praktikum ke layar konsol.

* **Parameter & Return:** Tidak menerima parameter dan tidak mengembalikan nilai (`None`).

* **Alur Logika:** Mencetak judul program ("Largest Monotonically Increasing Subsequence"), nama mata kuliah ("Tugas Praktikum 1 Teori Graf"), identitas kelompok ("Kelompok: 2"), dan kelas ("Kelas: C").

#### 4. `example()`

Fungsi demonstrasi otomatis untuk memperlihatkan cara kerja dan format keluaran algoritma sebelum pengguna memasukkan data sendiri.

* **Parameter & Return:** Tidak menerima parameter dan tidak mengembalikan nilai (`None`).

* **Alur Logika:** Mendefinisikan array statis `ex = [10, 22, 9, 33, 21, 50, 41, 60, 80]`, memanggil `longest_increasing_subsequence(ex)`, lalu mencetak array awal, panjang LMIS (`6`), dan hasil subsekuensnya (`[10, 22, 33, 50, 60, 80]`).

#### 5. `main()`

Fungsi pengendali utama (*entry point*) yang mengatur keseluruhan alur eksekusi program `lmis.py`.

* **Parameter & Return:** Tidak menerima parameter dan tidak mengembalikan nilai (`None`).

* **Alur Logika:**

  1. Memanggil `header()` dan `example()`.

  2. Meminta input jumlah elemen `n` menggunakan `get_valid_int("> ", min_val=0)`.

  3. Jika `n > 0`, melakukan perulangan sebanyak `n` kali untuk mengisi list `data` dengan bilangan bulat dari pengguna.

  4. Memanggil `longest_increasing_subsequence(data)` dan menampilkan hasil akhir ke layar.

## 2. The Knight's Tour (`knight_tour.py`)

### Deskripsi Masalah & Algoritma

Sebuah bidak kuda diletakkan pada sebarang kotak di papan catur berukuran $8 \times 8$. Kuda harus bergerak sesuai aturan catur (bentuk huruf L) untuk mengunjungi **seluruh 64 kotak** tepat satu kali.

* **Open Tour:** Kuda mengakhiri perjalanan di sebarang kotak pada langkah ke-64.

* **Closed Tour:** Kuda mengakhiri perjalanan di kotak yang memiliki jarak 1 langkah kuda (*attacking square*) menuju titik awal, membentuk sirkuit Hamiltonian tertutup.

Program ini menggunakan algoritma **Backtracking** yang dioptimalkan dengan heuristik **Warnsdorff's Rule** untuk menghindari jalan buntu (*dead-end*) sejak dini.

### Bedah Lengkap Fungsi (`knight_tour.py`)

#### 1. `countOptions(board, x, y, dir)`

Fungsi pembantu untuk menghitung derajat kebebasan (*degree*) dari suatu kotak tujuan. Ini merupakan inti dari **Warnsdorff's Rule**.

* **Parameter:**

  * `board` (`list[list[int]]`): Matriks 2D berukuran $N \times N$ yang merepresentasikan papan catur (`-1` berarti belum dikunjungi).

  * `x`, `y` (`int`): Koordinat kolom dan baris kotak yang sedang dievaluasi.

  * `dir` (`list[list[int]]`): Daftar 8 vektor arah pergerakan kuda.

* **Nilai Kembalian (`return`):**

  * `int`: Jumlah kotak valid di sekitar `(x, y)` yang masih kosong (`-1`).

* **Alur Logika:**

  * Melakukan iterasi pada ke-8 kemungkinan arah gerak kuda.

  * Menghitung koordinat baru `(nx, ny)` dan memeriksa apakah masih berada dalam batas papan (`0 <= nx < n` dan `0 <= ny < n`) serta belum dikunjungi (`board[ny][nx] == -1`). Setiap kotak yang memenuhi syarat menambah nilai `count`.

#### 2. `getSortedMoves(board, x, y, dir)`

Fungsi untuk menghasilkan daftar langkah valid dari posisi saat ini yang sudah diurutkan berdasarkan prioritas heuristik Warnsdorff.

* **Parameter:**

  * `board` (`list[list[int]]`), `x` (`int`), `y` (`int`), `dir` (`list[list[int]]`).

* **Nilai Kembalian (`return`):**

  * `list[list[int]]`: Daftar pasangan `[options, i]` yang sudah terurut menaik berdasarkan `options`, di mana `options` adalah jumlah langkah lanjutan dan `i` adalah indeks arah pada `dir`.

* **Alur Logika:**

  * Mengecek semua 8 arah langkah dari `(x, y)`.

  * Untuk setiap langkah yang valid dan kosong, fungsi memanggil `countOptions(board, nx, ny, dir)` untuk melihat seberapa "terpojok" kotak tujuan tersebut.

  * Menyimpan `[options, i]` ke dalam `moveList`, lalu memanggil `moveList.sort()` agar kotak dengan akses paling sedikit (paling terpojok) dicoba terlebih dahulu.

#### 3. `knightTourUtil(x, y, step, n, board, dir, startX, startY, closed)`

Fungsi rekursif utama yang menjalankan pencarian solusi menggunakan teknik **Depth-First Search (DFS) + Backtracking**.

* **Parameter:**

  * `x`, `y` (`int`): Posisi kuda saat ini.

  * `step` (`int`): Nomor urut langkah yang akan diisi berikutnya (`1` hingga `n * n - 1`).

  * `n` (`int`): Ukuran sisi papan catur (`8`).

  * `board` (`list[list[int]]`): Matriks status papan catur.

  * `dir` (`list[list[int]]`): Daftar 8 arah gerak kuda.

  * `startX`, `startY` (`int`): Koordinat titik awal perjalanan kuda.

  * `closed` (`bool`): Penanda mode perjalanan (`True` untuk Closed Tour, `False` untuk Open Tour).

* **Nilai Kembalian (`return`):**

  * `bool`: `True` jika seluruh papan berhasil dikunjungi sesuai mode yang dipilih, atau `False` jika jalur menemui jalan buntu.

* **Alur Logika:**

  1. **Base Case (`if step == n * n`):** Seluruh 64 kotak telah dikunjungi.

     * Jika `closed` bernilai `False` (Open Tour), langsung mengembalikan `True`.

     * Jika `closed` bernilai `True` (Closed Tour), fungsi memeriksa ke-8 arah dari posisi terakhir `(x, y)`. Jika salah satunya mengarah ke `(startX, startY)`, kembalikan `True`; jika tidak, kembalikan `False`.

  2. **Recursive Step:** Memanggil `getSortedMoves` untuk mendapatkan daftar langkah terurut.

  3. Melakukan iterasi untuk setiap kandidat langkah: menandai `board[ny][nx] = step`, lalu memanggil `knightTourUtil` secara rekursif untuk `step + 1`.

  4. **Backtracking:** Jika pemanggilan rekursif mengembalikan `False`, kotak tersebut dikosongkan kembali (`board[ny][nx] = -1`) agar bisa digunakan oleh cabang pencarian lain.

#### 4. `knightTour(square, startX, startY, closed)`

Fungsi pembungkus (*wrapper*) yang menyiapkan papan catur awal dan memulai proses pencarian rute.

* **Parameter:**

  * `square` (`int`): Ukuran dimensi papan catur (misalnya `8` untuk $8 \times 8$).

  * `startX`, `startY` (`int`): Koordinat awal kuda (berbasis indeks 0).

  * `closed` (`bool`): Mode perjalanan (`True` untuk Closed Tour, `False` untuk Open Tour).

* **Nilai Kembalian (`return`):**

  * `list[list[int]]`: Matriks papan catur berisi urutan langkah `0` hingga `63` jika solusi ditemukan, atau list kosong `[]` jika tidak ada solusi.

* **Alur Logika:**

  * Mendefinisikan array `dir` berisi 8 kombinasi pergerakan huruf L kuda (`[2, 1]`, `[1, 2]`, dst.).

  * Membuat matriks 2D `board` berukuran `square x square` yang seluruh elemennya bernilai `-1`.

  * Menetapkan titik awal `board[startY][startX] = 0` dan memanggil `knightTourUtil` mulai dari `step = 1`.

#### 5. `visualizeTour(board, closed)`

Fungsi untuk merender hasil matriks langkah kuda menjadi visualisasi grafis rute perjalanan menggunakan pustaka `matplotlib`.

* **Parameter:**

  * `board` (`list[list[int]]`): Matriks solusi papan catur dari fungsi `knightTour`.

  * `closed` (`bool`): Penanda apakah garis penutup siklus perlu digambar.

* **Nilai Kembalian (`return`):**

  * `None` (Menampilkan jendela plot grafik secara interaktif).

* **Alur Logika:**

  1. **Pemetaan Koordinat:** Membuat dictionary `positions` yang memetakan setiap nomor langkah (`0` sampai `63`) ke titik tengah kotak papan catur `(x + 0.5, y + 0.5)`.

  2. **Menggambar Grid Papan:** Menggunakan `plt.subplots` dan perulangan garis horizontal/vertikal abu-abu untuk membentuk kotak catur $8 \times 8$.

  3. **Menggambar Panah Perjalanan:** Melakukan iterasi dari langkah `0` hingga `62`, lalu menggambar panah hitam (`ax.annotate`) dari posisi `step` menuju `step + 1`.

  4. **Penutup Sirkuit & Titik Awal:** Jika `closed == True`, menggambar panah merah dari langkah terakhir (`63`) kembali ke titik awal (`0`). Titik awal juga ditandai dengan lingkaran merah (`ax.scatter`).

  5. **Penyesuaian Sumbu:** Mengatur `ax.set_ylim(n, 0)` agar koordinat `(0, 0)` berada di sudut kiri atas sesuai indeks matriks, menghilangkan angka sumbu (`set_xticks([])`), dan menampilkan jendela dengan `plt.show()`.

## Prasyarat & Instalasi

Pastikan **Python 3.x** sudah terinstal di sistem Anda. Untuk menjalankan visualisasi pada program *Knight's Tour*, instal pustaka `matplotlib`:

```
pip install matplotlib

```

## Cara Menjalankan Program

### 1. Menjalankan Program LMIS

```
python lmis.py

```

Ikuti instruksi di terminal untuk memasukkan jumlah angka dan nilai-nilai elemennya.

### 2. Menjalankan Program Knight's Tour

```
python knight_tour.py

```

1. Masukkan indeks koordinat awal `x` (`0`-`7`) dan `y` (`0`-`7`).

2. Pilih mode perjalanan (`1` untuk Open Tour, `2` untuk Closed Tour).

3. Jendela grafik `matplotlib` akan terbuka menampilkan visualisasi rute perjalanan kuda.
