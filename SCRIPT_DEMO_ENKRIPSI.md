# Script Demo Video — Bagian Enkripsi RSA (TPS / Bilik Suara)

> **Cara pakai pas take video:**
> - **Ctrl + F di file ini** pakai tag `#01` s/d `#07` atau `#QA` buat lompat cepat ke naskah.
> - **Ctrl + F di `RSA.py`** pakai kata kunci di kolom **"Ctrl+F di `RSA.py`"** biar langsung loncat ke baris kode yang mau disorot.

---

## Peta Cepat Ctrl + F (Cheat Sheet)

| Urutan | Bagian | Ctrl+F di File Ini | Ctrl+F di `RSA.py` | Baris `RSA.py` |
| :---: | :--- | :--- | :--- | :---: |
| 1 | Opening & Transisi | `#01` | — | — |
| 2 | Mapping Kandidat (Plaintext `M`) | `#02` | `self.candidates =` | `127–131` |
| 3 | Fungsi Matematika `mod_pow` | `#03` | `[RUMUS: MOD-POW]` | `69–81` |
| 4 | Pemilihan Paslon di Bilik Suara | `#04` | `def select_candidate` | `350–361` |
| 5 | Proses Enkripsi Suara (`C = M^e mod n`) | `#05` | `[RUMUS: ENKRIPSI]` | `369–393` |
| 6 | Simpan ke Kotak Suara & Struk Anonim | `#06` | `def send_vote` | `395–424` |
| 7 | Demo Langsung di GUI + Closing | `#07` | — | GUI Tab 2 |
| Bonus | Antisipasi Pertanyaan Dosen | `#QA` | — | — |

---

## `#01` — Opening & Transisi dari Bagian Key Generation

**[AKSI DI LAYAR]:** Mulai dari tampilan `RSA.py` atau langsung setelah rekan tim selesai menjelaskan tahap *Key Generation* (Kunci KPU).

**[BACA]:**
> "Halo, saya [Nama Kamu], NRP [NRP Kamu]. Di sini saya akan menjelaskan dan mendemokan **tahap kedua**, yaitu **proses enkripsi suara pemilih di Bilik Suara (TPS)**.
>
> Setelah KPU membangkitkan pasangan kunci di tahap pertama, sekarang TPS menerima **kunci publik `(e, n)`**. Kunci publik inilah yang dipakai untuk mengenkripsi pilihan suara pemilih menjadi ciphertext sebelum masuk ke kotak suara, sehingga pilihan asli pemilih tetap rahasia."

---

## `#02` — Representasi Suara Kandidat (Plaintext `M`)

- **Ctrl+F di `RSA.py`:** `self.candidates =` *(baris 127–131)*

**[AKSI DI LAYAR]:** Highlight dictionary `self.candidates`.

**[BACA]:**
> "Pertama, karena algoritma RSA bekerja pada bilangan bulat, setiap pasangan calon kita representasikan dulu ke dalam kode angka sebagai **plaintext `M`**.
>
> Bisa dilihat di `self.candidates`:
> - **Paslon 1** memiliki plaintext `M = 11`
> - **Paslon 2** memiliki plaintext `M = 22`
> - **Paslon 3** memiliki plaintext `M = 33`
>
> Jadi nanti yang masuk ke perhitungan enkripsi bukan teks nama paslonnya, melainkan nilai numerik `M` ini."

---

## `#03` — Inti Matematika: Eksponensiasi Modular (`mod_pow`)

- **Ctrl+F di `RSA.py`:** `[RUMUS: MOD-POW]` *(baris 69–81)*

**[AKSI DI LAYAR]:** Highlight fungsi `mod_pow(base, exp, mod)` dari baris 69 sampai 81.

**[BACA]:**
> "Sekarang kita lihat fungsi matematika inti yang digunakan untuk enkripsi, yaitu **`mod_pow(base, exp, mod)`**. Fungsi ini kita bangun dari nol tanpa library kriptografi tambahan untuk menghitung rumus eksponensiasi modular: `(base ^ exp) mod mod`.
>
> Di sini kita menggunakan algoritma **Square-and-Multiply** atau *Binary Exponentiation*, bukan langsung menghitung `base ** exp` dulu baru di-modulo, supaya komputasinya jauh lebih cepat dengan kompleksitas **$O(\log \text{exp})$** dan menghindari angka pangkat yang membengkak.
>
> Cara kerjanya sederhana:
> 1. Kita mulai dari `result = 1` dan `base = base % mod`.
> 2. Selama `exp > 0`, kita cek bit terakhirnya dengan `if exp % 2 == 1`. Kalau ganjil, kita lakukan langkah **Multiply**: `result = (result * base) % mod`.
> 3. Lalu kita geser bit eksponen ke kanan dengan `exp = exp >> 1` (sama dengan dibagi 2).
> 4. Terakhir kita lakukan langkah **Square**: `base = (base * base) % mod`.
>
> Setelah loop selesai, `result` inilah hasil perpangkatan modularnya."

---

## `#04` — Pemilihan Kandidat di Bilik Suara (`select_candidate`)

- **Ctrl+F di `RSA.py`:** `def select_candidate` *(baris 350–361)*

**[AKSI DI LAYAR]:** Highlight fungsi `select_candidate`.

**[BACA]:**
> "Selanjutnya, bagaimana proses ini berjalan di antarmuka TPS? Saat pemilih mengklik foto salah satu paslon, fungsi **`select_candidate`** akan terpanggil.
>
> Pertama sistem melakukan validasi `if not self.public_key` — artinya bilik suara tidak bisa digunakan kalau mesin KPU belum membangkitkan kunci publik.
>
> Jika kunci sudah aktif, sistem menyimpan ID kandidat ke `self.selected_cand`, menyalakan indikator bingkai hijau pada paslon yang dipilih, lalu langsung memanggil fungsi **`self.encrypt_vote()`**."

---

## `#05` — Proses Enkripsi Suara (`encrypt_vote`)

- **Ctrl+F di `RSA.py`:** `[RUMUS: ENKRIPSI]` *(baris 383 — fungsi penuh di baris 369–393)*

**[AKSI DI LAYAR]:** Highlight baris 377 (`e, n = self.public_key`) dan baris 383–385 (`c = mod_pow(m, e, n)`).

**[BACA]:**
> "Di dalam fungsi **`encrypt_vote`**, kita mengambil plaintext `m` dari kandidat yang dipilih dan mengambil kunci publik `(e, n)` dari `self.public_key`.
>
> Lalu di baris yang ditandai **`[RUMUS: ENKRIPSI]`**, suara pemilih dienkripsi menggunakan rumus RSA:
> **`C = M^e mod n`** melalui pemanggilan `c = mod_pow(m, e, n)`.
>
> Hasil ciphertext `c` disimpan ke `self.current_ciphertext`, sementara seluruh detail langkah perhitungannya langsung ditampilkan ke layar log diagnostik TPS agar prosesnya transparan. Setelah enkripsi selesai, tombol **`CONFIRM VOTE`** baru diaktifkan."

---

## `#06` — Pengiriman Suara Anonim ke Kotak Suara (`send_vote`)

- **Ctrl+F di `RSA.py`:** `def send_vote` *(baris 395–424)*

**[AKSI DI LAYAR]:** Highlight baris 398–405 (`vote_id`, `ballot_box.append`, dan bagian `# Reset TPS`).

**[BACA]:**
> "Saat pemilih menekan tombol **`CONFIRM VOTE`**, fungsi **`send_vote`** dijalankan.
>
> Ada tiga hal penting di sini untuk menjaga kerahasiaan suara:
> 1. Sistem membuat ID struk acak menggunakan UUID (`VOTE-XXXXXX`), lalu yang disimpan ke `self.ballot_box` **hanyalah `id` dan `ciphertext`**. Plaintext pilihan asli **tidak ikut disimpan**, jadi isi kotak suara aman jika dilihat pihak luar.
> 2. Setelah suara masuk, variabel `self.current_ciphertext` dan `self.selected_cand` langsung di-reset ke kosong, sehingga pemilih berikutnya tidak bisa melihat pilihan sebelumnya.
> 3. Sistem mencetak bukti struk ke log printer di Tab 3 dengan status `SECURED` tanpa menampilkan nama kandidat yang dipilih."

---

## `#07` — Demo Langsung di Aplikasi GUI & Closing

**[AKSI DI LAYAR]:** Pindah ke jendela aplikasi GUI (**Tab 2: BILIK SUARA**). Pastikan kunci dari Tab 1 sudah di-generate (misal Preset 1: `p = 61, q = 53`).

### Tabel Angka Hasil Enkripsi (Biar Tidak Salah Sebut Pas Demo)

| Preset | Kunci Publik `(e, n)` | Paslon 1 (`M = 11`) | Paslon 2 (`M = 22`) | Paslon 3 (`M = 33`) |
| :--- | :---: | :---: | :---: | :---: |
| **SET 1 (`61, 53`)** | `(7, 3233)` | `C = 1880` | `C = 1398` | `C = 2417` |
| **SET 2 (`157, 173`)** | `(5, 27161)` | `C = 25246` | `C = 20203` | `C = 23553` |

**[AKSI & BACA]:**
1. *(Tunjuk bar atas di Tab 2)*
   > "Sekarang kita langsung demo di aplikasinya. Di bagian atas terlihat `STATUS KUNCI` sudah aktif menggunakan kunci publik `(7, 3233)` dari KPU."
2. *(Klik foto **Paslon 1**)*
   > "Misalnya pemilih memilih **Paslon 1**. Begitu diklik, bingkainya menyala hijau dan di layar log bawah langsung muncul proses enkripsinya: plaintext `M = 11` dipangkatkan kunci publik `e = 7` modulo `n = 3233`, menghasilkan ciphertext **`C = 1880`**. Jadi suara `11` sekarang sudah berubah menjadi angka acak `1880`."
3. *(Klik tombol **`CONFIRM VOTE`**, lalu klik **OK** pada popup)*
   > "Sekarang kita klik **`CONFIRM VOTE`** untuk memasukkan suara ke kotak suara. Muncul notifikasi suara terkirim, dan kita otomatis diarahkan ke Tab 3. Di sebelah kiri terlihat struk bukti `RECEIPT: VOTE-XXXXXX` dengan status `SECURED`, tanpa membocorkan pilihan kandidatnya."
4. *(Closing / Oper ke teman)*
   > "Sekian penjelasan dan demo untuk tahap enkripsi di Bilik Suara. Selanjutnya tahap dekripsi dan rekapitulasi kotak suara akan dijelaskan oleh rekan saya. Terima kasih."

---

## `#QA` — Cheat Sheet Singkat Kalau Ditanya (Opsional)

- **Kenapa pakai `mod_pow` sendiri, nggak langsung `m ** e % n`?**
  > Karena kalau eksponennya besar, `m ** e` akan menghasilkan angka yang sangat besar sebelum di-modulo. Dengan *Square-and-Multiply* (`mod_pow`), setiap langkah langsung di-modulo `n` sehingga memori kecil dan waktunya $O(\log e)$.
- **Kenapa enkripsi pakai kunci publik `(e, n)`, bukan kunci privat?**
  > Karena di skema RSA asimetris, kunci publik boleh didistribusikan ke seluruh TPS untuk **mengunci (enkripsi)** suara, sedangkan hanya KPU yang memegang kunci privat `(d, n)` untuk **membuka (dekripsi)** saat rekapitulasi.
- **Kalau ada orang mengintip `self.ballot_box`, apakah bisa tahu pemilih memilih siapa?**
  > Tidak langsung terlihat karena yang tersimpan hanya ciphertext `C` (misalnya `1880`), bukan plaintext `11`. Untuk mengembalikan `1880` menjadi `11`, dibutuhkan kunci privat `d` milik KPU.
