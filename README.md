# Bikin Bot Telegram Sendiri dari HP — Python, Gratis, Tanpa Laptop

Tiga bot Telegram latihan yang dibuat dari HP saja, memakai Python dan
library `python-telegram-bot`. Dibuat untuk menemani tutorial YouTube
**"Bikin Bot Telegram Sendiri dari HP — Python, Gratis, Tanpa Laptop"**
di channel Bu Ah.

Video tutorial: (tautan menyusul — akan diisi setelah video terbit)

Lanjutan dari tutorial #9, "Coding dari Nol di HP" — Python dasar
(print, variabel, kondisi, perulangan) sudah dibahas di sana dan tidak
diulang di sini.

## Yang dibuat

| File | Perintah | Yang dilakukan |
| --- | --- | --- |
| `bot_sapaan.py` | `/start`, `/help`, sapaan | Membalas sapaan sesuai sapaannya (halo, selamat pagi, selamat malam, ...) |
| `bot_kalkulator.py` | `/hitung`, pesan hitungan | Menghitung `2+3` → `5`, dengan parser aman (bukan `eval` mentah) |
| `bot_catatan.py` | `/catat`, `/lihat`, `/hapus` | Menyimpan catatan ke file `catatan.txt` di HP |

## Cara menjalankan (dari HP, Termux)

```sh
pkg install python
pip install python-telegram-bot
export TELEGRAM_BOT_TOKEN=<token bot kalian>
python3 bot_sapaan.py
```

Bot jalan selama Termux berjalan. Buka Telegram, cari bot kalian,
kirim `/start`. Penjelasan langkah demi langkah ada di `PANDUAN.md`.

## Daftar bot dulu (BotFather)

1. Di Telegram, cari `@BotFather` (centang terverifikasi).
2. Kirim `/newbot`, beri nama tampilan, lalu username yang **harus
   berakhiran `bot`** (mis. `MyFirstBot`).
3. BotFather membalas **token API** (format `angka:huruf` panjang).

## Keamanan token — baca dulu

- Token = **kata sandi bot**. Siapa pun yang memegangnya bisa
  mengendalikan bot kalian.
- **Jangan pernah** membagikan token, mengirimnya di grup, atau
  menulisnya di dalam kode.
- Token disimpan di environment variable `TELEGRAM_BOT_TOKEN`, bukan
  di file kode — supaya kode ini aman dibagikan ke GitHub.
- Kalau token bocor: kirim `/revoke` ke BotFather, lalu pakai token
  baru. Token bisa dilihat lagi lewat `/mybots` → pilih bot →
  `API Token`.

## Batas yang jujur

- Bot **mati** kalau Termux ditutup, HP tidur, atau baterai habis.
  Bot jalan dengan polling: ia bertanya terus ke server Telegram,
  jadi ia hanya hidup selama Termux berjalan.
- Tips supaya bertahan lebih lama: `termux-wake-lock` dan jalankan di
  dalam `tmux`. Itu memperpanjang, bukan membuat bot hidup selamanya.
- Bot online 24 jam butuh server (berbayar/murah) — jangan percaya
  janji "online terus gratis selamanya". Cek harga di situs resmi
  penyedia server sebelum memutuskan.
- `bot_catatan.py` menyimpan ke **file teks biasa**, bukan database:
  kalau `catatan.txt` terhapus, catatan hilang dan tidak ada
  cadangannya; catatan tidak ikut pindah kalau ganti HP.

## Apa yang sudah diuji, apa yang belum

Sudah diuji (28 Nov 2026, di komputer, tanpa koneksi ke Telegram):

- Semua file lolos `python3 -m py_compile`.
- `bot_kalkulator.py`: parser aman diuji langsung — `2+3` → `5`,
  `12*4` → `48`, `10/4` → `2.5`, pembagian dengan nol ditolak
  dengan pesan ramah, dan ekspresi berbahaya (mis. yang mencoba
  menjalankan kode) ditolak parser.
- `bot_sapaan.py` dan `bot_catatan.py`: handler diuji dengan
  update/context tiruan (mock) — balasan sapaan dan simpan/lihat/
  hapus catatan berjalan tanpa error.
- Setiap file diuji membangun `Application` dan mendaftarkan
  handler-nya tanpa menjalankan `run_polling()`.

Belum diuji:

- Bot **belum** diuji dari HP sungguhan (Termux) dan **belum** diuji
  dengan menekan tombol di Telegram sungguhan — langkahnya mengikuti
  panduan resmi BotFather dan dokumentasi `python-telegram-bot`,
  dan akan diperbarui di sini setelah diuji dari HP.

## Repo terkait

- Tutorial #9 (Python dasar dari HP): tanya di komentar video.
- [drama-ai-pipeline](https://github.com/buahrasa01-hub/drama-ai-pipeline)
  — panduan membuat video drama pendek pakai AI.
- [cloud9-booth-game](https://github.com/buahrasa01-hub/cloud9-booth-game)
  — contoh game yang dibuat dari HP.

Kalau repo ini berguna, beri bintang di GitHub. Dibuat dengan bantuan
AI Muse; narasi video dibacakan suara AI HeyGen; kode di sini dibuat
pakai AI dan diperiksa.

Lisensi: MIT — lihat `LICENSE`.
