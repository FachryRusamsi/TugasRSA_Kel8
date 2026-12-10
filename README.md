# RSA E-Voting Simulator (From Scratch)

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![GUI](https://img.shields.io/badge/GUI-CustomTkinter-1f6aa5)
![License](https://img.shields.io/badge/License-MIT-green)

Simulasi mesin **E-Voting Nasional** bergaya *skeuomorphic* berbasis Python dan CustomTkinter yang mengimplementasikan algoritma kriptografi asimetris **Rivest–Shamir–Adleman (RSA)** secara penuh dari nol (*from scratch*) tanpa pustaka kriptografi pihak ketiga.

Proyek ini dibuat untuk memenuhi tugas mata kuliah **Kriptografi** dengan tujuan menampilkan transparansi setiap tahap aritmatika modulo—mulai dari pembangkitan kunci KPU, enkripsi suara di bilik TPS, hingga dekripsi dan audit kotak suara saat rekapitulasi.

---

## Anggota Kelompok

| Nama | NRP |
| :--- | :--- |
| Muhammad Fachry Shalahuddin Rusamsi | `5027241031` |
| Prabaswara Febrian Winandika | `5027241069` |
| Gemilang Ananda Lingua | `5027241076` |

---

## Fitur Utama

- **Implementasi RSA Murni (*From Scratch*)**: Seluruh operasi matematika (GCD, Extended Euclidean, Modular Inverse, Uji Prima $6k \pm 1$, dan *Square-and-Multiply* Modular Exponentiation) ditulis mandiri tanpa `pycryptodome` atau `cryptography`.
- **Antarmuka Mesin Fisik (*Skeuomorphic GUI*)**: Mensimulasikan perangkat keras pemilu dengan indikator LED 3 tahap, layar diagnostik monokrom, struk printer termal, serta grafik batang tabulasi bergaya LED.
- **Log Diagnostik Real-Time**: Menampilkan rumus dan hasil perhitungan langkah demi langkah di setiap tahap agar proses enkripsi dan dekripsi mudah diaudit.
- **Preset & Manual Override Prima**: Mendukung pilihan cepat pasangan prima (`61, 53` dan `157, 173`) maupun input manual bilangan prima $(p, q)$ oleh operator KPU.

---

## Alur Kerja Sistem

```mermaid
flowchart LR
    A["1. Panel Kontrol KPU<br/>Input Prima (p, q)<br/>Generate (e, n) & (d, n)"] --> B["2. Bilik Suara TPS<br/>Pilih Paslon (M)<br/>Enkripsi C = M^e mod n"]
    B --> C["Kotak Suara Digital<br/>Simpan Receipt ID & Ciphertext C"]
    C --> D["3. Rekapitulasi & Audit<br/>Dekripsi M = C^d mod n<br/>Tabulasi Grafik LED"]
```

1. **Panel Kontrol KPU (*Key Generation*)**: Operator memasukkan dua bilangan prima $p$ dan $q$. Sistem memvalidasi keprimaan, menghitung modulus $n$, Euler's Totient $\varphi(n)$, kunci publik $(e, n)$, dan kunci privat $(d, n)$.
2. **Bilik Suara TPS (*Anonymized Encryption*)**: Pemilih memilih kandidat (ID plaintext `11`, `22`, atau `33`). Sistem mengenkripsi pilihan menggunakan kunci publik $(e, n)$ menjadi ciphertext $C$, lalu memasukkan tiket suara anonim ke kotak suara beserta bukti struk (`VOTE-XXXXXX`).
3. **Kotak Suara & Rekapitulasi (*Decryption & Audit*)**: Dengan kunci privat KPU $(d, n)$, sistem mendekripsi seluruh ciphertext di kotak suara kembali ke plaintext $M$, memvalidasi suara, mencetak log audit, dan menampilkan grafik batang tabulasi.

---

## Landasan Matematis & Modul RSA

Persamaan inti RSA yang diimplementasikan di [`RSA.py`](RSA.py):

$$n = p \times q, \qquad \varphi(n) = (p - 1)(q - 1)$$

$$d \cdot e \equiv 1 \pmod{\varphi(n)}$$

$$\text{Enkripsi: } C = M^e \bmod n \qquad \text{Dekripsi: } M = C^d \bmod n$$

### Ringkasan Fungsi Inti

| Fungsi | Parameter | Deskripsi |
| :--- | :--- | :--- |
| `gcd(a, b)` | `a, b: int` | Mencari FPB dengan Algoritma Euclidean iteratif untuk memastikan $\gcd(e, \varphi(n)) = 1$. |
| `extended_gcd(a, b)` | `a, b: int` | Algoritma Euclidean Diperluas untuk memperoleh koefisien Bézout $(x, y)$ sehingga $ax + by = \gcd(a, b)$. |
| `mod_inverse(e, phi)` | `e, phi: int` | Menghitung eksponen privat $d$ sebagai invers perkalian modular dari $e \bmod \varphi(n)$. |
| `is_prime(n)` | `n: int` | Uji bilangan prima deterministik metode $6k \pm 1$ hingga $\sqrt{n}$. |
| `mod_pow(base, exp, mod)` | `base, exp, mod: int` | Eksponensiasi modular cepat (*Square-and-Multiply*) dengan kompleksitas waktu $O(\log \text{exp})$. |
| `generate_keypair(p, q)` | `p, q: int` | Memvalidasi $(p, q)$ dan menghasilkan pasangan kunci `((e, n), (d, n), n, phi)`. |

### Contoh Perhitungan Aktual (Preset 1: `p = 61`, `q = 53`)

| Tahap | Perhitungan | Hasil |
| :--- | :--- | :--- |
| Modulus ($n$) | $61 \times 53$ | `3233` |
| Totient ($\varphi(n)$) | $(61 - 1)(53 - 1) = 60 \times 52$ | `3120` |
| Kunci Publik $(e, n)$ | Bilangan terkecil $e \ge 3$ dengan $\gcd(e, 3120) = 1$ | `(7, 3233)` |
| Kunci Privat $(d, n)$ | $7 \times d \equiv 1 \pmod{3120}$ | `(1783, 3233)` |
| Enkripsi Paslon 1 ($M = 11$) | $C = 11^7 \bmod 3233$ | `1880` |
| Dekripsi Audit ($C = 1880$) | $M = 1880^{1783} \bmod 3233$ | `11` (Valid) |

---

## Struktur Proyek

```text
.
├── RSA.py                 # Implementasi RSA from scratch & aplikasi GUI E-Voting
├── assets/                # Foto kandidat yang ditampilkan di Bilik Suara
│   ├── paslon1.jpg
│   ├── paslon2.jpg
│   └── paslon3.jpg
├── tests/
│   └── test_rsa.py        # Unit test modul matematika RSA & round-trip enkripsi/dekripsi
├── requirements.txt       # Daftar dependensi Python
├── LICENSE                # Lisensi MIT
├── .gitignore             # Konfigurasi berkas yang diabaikan Git
└── README.md              # Dokumentasi proyek
```

---

## Instalasi & Cara Menjalankan

### Prasyarat

- Python **3.10** atau lebih baru (dengan dukungan `tkinter` bawaan).

### 1. Clone Repositori

```bash
git clone https://github.com/FachryRusamsi/TugasRSA_Kel8.git
cd TugasRSA_Kel8
```

### 2. Buat Virtual Environment (Opsional namun Disarankan)

**Windows (PowerShell):**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**Linux / macOS:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Pasang Dependensi

```bash
pip install -r requirements.txt
```

### 4. Jalankan Aplikasi

```bash
python RSA.py
```

### 5. Jalankan Unit Test

```bash
python -m unittest discover -s tests -v
```

---

## Catatan Keamanan

> **Khusus Tujuan Edukasi:** Bilangan prima berukuran kecil (seperti `61` dan `53`) serta pemilihan eksponen publik kecil digunakan dalam simulator ini agar seluruh proses perhitungan RSA dapat ditampilkan secara transparan dan mudah diverifikasi secara manual. Untuk sistem produksi nyata, algoritma RSA memerlukan kunci minimal 2048-bit beserta skema padding yang aman seperti OAEP.

---

## Lisensi

Proyek ini dilisensikan di bawah [MIT License](LICENSE).
