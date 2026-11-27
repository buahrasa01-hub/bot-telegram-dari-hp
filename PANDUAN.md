# Panduan — Bikin Bot Telegram Sendiri dari HP

Panduan langkah demi langkah untuk tutorial YouTube "Bikin Bot
Telegram Sendiri dari HP — Python, Gratis, Tanpa Laptop" (channel
Bu Ah). Semua langkah memakai HP Android + Termux. Tidak ada laptop,
tidak ada aplikasi berbayar.

> Angka dan perintah di panduan ini dicek pada 28 November 2026.
> Perangkat lunak bisa berubah — kalau suatu hari perintahnya berbeda,
> cek di situs resmi BotFather / python-telegram-bot.

## 0. Syarat

- HP Android dengan Termux (sudah dipakai di tutorial #9).
- Akun Telegram.
- Python dasar dari tutorial #9 (print, variabel, kondisi, perulangan)
  — tidak diulang di panduan ini.

## 1. Daftarkan bot di BotFather

1. Buka Telegram, cari `@BotFather`. Pastikan akunnya punya tanda
   centang terverifikasi — banyak akun palsu bernama mirip.
2. Ketuk mulai, lalu kirim `/newbot`.
3. BotFather bertanya nama tampilan bot. Bebas, mis. `Bot Belajar
   Bu Ah`. Nama tampilan boleh mengandung spasi dan boleh diubah
   nanti.
4. BotFather bertanya username bot. Aturannya: username **harus
   berakhiran `bot`**, mis. `MyFirstBot` atau `BotBelajarBuAhBot`.
   Username harus unik — kalau sudah dipakai orang lain, BotFather
   menolak dan meminta nama lain. Siapkan 2–3 pilihan cadangan.
5. Kalau diterima, BotFather membalas dengan **token API** (format
   `angka:huruf` panjang) dan tautan ke bot kalian.

### Jaga token kalian

- Token = kata sandi bot. Jangan dibagikan ke siapa pun, jangan
  dikirim di grup, jangan ditulis di komentar atau status, jangan
  dimasukkan ke dalam kode.
- Simpan token di environment variable `TELEGRAM_BOT_TOKEN` (lihat
  bab 3), bukan di dalam file kode.
- Kalau token bocor: kirim `/revoke` ke BotFather, pilih bot kalian,
  lalu pakai token baru.
- Lupa token? Kirim `/mybots` ke BotFather → pilih bot → `API Token`.
- Percantik profil bot (opsional): `/setdescription` untuk deskripsi,
  `/setabouttext` untuk teks singkat, `/setuserpic` untuk foto profil.

## 2. Siapkan Python di HP

Di Termux:

```sh
pkg install python
python3 --version
```

Perintah pertama memasang Python (kalau belum ada dari tutorial #9).
Perintah kedua memeriksa versinya — library bot butuh Python 3.8 ke
atas.

## 3. Pasang library bot

```sh
pip install python-telegram-bot
```

Library ini yang menangani bicara dengan server Telegram, menerima
pesan, dan mengirim balasan. Kita tinggal menulis aturan botnya.

## 4. Simpan token di environment variable

Di Termux, sebelum menjalankan bot:

```sh
export TELEGRAM_BOT_TOKEN=<tempel token kalian di sini>
```

Tanpa spasi di sekitar tanda `=`, tanpa tanda petik. Variabel ini
hanya berlaku selama jendela Termux itu terbuka — kalau Termux
ditutup, ketik lagi sebelum menjalankan bot.

## 5. Jalankan bot pertama (sapaan)

Salin file `bot_sapaan.py` ke HP kalian (atau tulis ulang dengan
`nano bot_sapaan.py`), lalu:

```sh
python3 bot_sapaan.py
```

Kalau tidak ada pesan error, bot sudah jalan. Termux akan terlihat
diam — itu normal, bot sedang menunggu pesan masuk.

Buka Telegram, cari bot kalian, lalu uji:

- `/start` → bot membalas sapaan pembuka.
- `/help` → bot menampilkan daftar perintah.
- `halo` → "Halo juga! Ada yang bisa saya bantu?"
- `selamat pagi` → "Selamat pagi juga! ..."
- `selamat malam` → "Selamat malam juga! ..."
- `saya lapar` → bot menjawab sopan bahwa ia belum mengerti.

## 6. Bot kalkulator

```sh
python3 bot_kalkulator.py
```

Uji dari Telegram:

- `/hitung 2+3` → `2+3 = 5`
- `/hitung 12*4` → `12*4 = 48`
- kirim `10/4` langsung → `10/4 = 2.5`
- `/hitung 5/0` → "Pembagian dengan nol tidak bisa dihitung."
- kirim `halo` → bot menjawab ia hanya bisa menghitung.

### Kenapa tidak pakai eval()?

`eval()` menjalankan kode Python apa pun dari pesan. Orang iseng bisa
mengirim perintah berbahaya lewat pesan, dan `eval` akan
menjalankannya. Bot ini memakai parser aman berbasis modul `ast`:
hanya angka dan operator `+ - * / % **` serta kurung `()` yang
diizinkan; sisanya ditolak. Jangan pernah mengganti parser ini dengan
`eval` mentah.

## 7. Bot catatan

```sh
python3 bot_catatan.py
```

Uji dari Telegram:

- `/catat beli pulsa besok pagi` → "Dicatat: beli pulsa besok pagi"
- `/catat bayar listrik tanggal 5` → dicatat juga
- `/lihat` → bot menampilkan daftar bernomor
- `/hapus` → semua catatan dihapus (tidak bisa dikembalikan)

Catatan tersimpan di file `catatan.txt`, di folder yang sama dengan
file bot. Ingat batasnya: file teks biasa, bukan database. Kalau file
terhapus, catatan hilang. Kalau ganti HP, salin sendiri file itu.

## 8. Kalau bot tidak membalas

Periksa tiga hal ini dulu:

1. **Token** — sudah di-`export` sebelum menjalankan? Tokennya benar,
   tanpa spasi berlebih?
2. **Termux masih jalan?** — kalau jendela Termux tertutup, bot mati.
   Jalankan lagi dari bab 4.
3. **Bot yang benar?** — pastikan pesan dikirim ke bot kalian, bukan
   ke BotFather.

Kalau ada tulisan error di Termux, baca baris terakhirnya: di sana
tertulis jenis kesalahan dan baris kode ke berapa.

## 9. Supaya bot bertahan lebih lama

- `termux-wake-lock` — minta HP tidak tidur selama Termux jalan.
- Jalankan bot di dalam `tmux` — sesi tetap jalan meski layar HP
  mati.

Keduanya hanya memperpanjang. Bot tetap mati kalau Termux ditutup
atau HP mati. Bot online 24 jam butuh server — cek harga di situs
resmi penyedia server; jangan percaya janji gratis selamanya.

## 10. Jadikan portofolio

Buat repo GitHub publik, unggah tiga file bot ini, dan tulis di
README: apa yang dilakukan bot, cara menjalankannya, dan apa yang
sudah diuji. Repo seperti itu adalah bukti nyata bahwa kalian bisa
membuat sesuatu yang jalan.

## Struktur repo ini

- `bot_sapaan.py` — latihan 1: jawab sapaan
- `bot_kalkulator.py` — latihan 2: kalkulator + parser aman
- `bot_catatan.py` — latihan 3: catat / lihat / hapus
- `README.md` — ringkasan + cara jalan + batas jujur
- `PANDUAN.md` — panduan ini
- `LICENSE` — MIT

Dibuat dengan bantuan AI Muse; kode dibuat pakai AI dan diperiksa.
