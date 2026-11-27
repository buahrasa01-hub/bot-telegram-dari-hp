"""Bot Telegram latihan 3: pengingat/catatan yang disimpan ke file.

Perintah:
/catat <isi>  — simpan satu catatan ke catatan.txt
/lihat         — tampilkan semua catatan
/hapus         — kosongkan semua catatan (tidak bisa dikembalikan)

Catatan disimpan sebagai baris-baris teks di file catatan.txt, di folder
yang sama dengan file ini. Tidak ada server, tidak ada database.

BATAS YANG JUJUR: ini file teks biasa, bukan database. Kalau file
catatan.txt terhapus, semua catatan ikut hilang dan tidak ada
cadangannya. Kalau HP ganti, catatan tidak ikut pindah kecuali file
itu disalin sendiri. Satu bot = satu file catatan untuk semua orang
yang memakainya (bot ini belum membedakan siapa pengirimnya).

Jalankan dari Termux (atau terminal apa pun):
    export TELEGRAM_BOT_TOKEN=<token bot kalian>
    python3 bot_catatan.py

Token TIDAK PERNAH ditulis di dalam file ini. Token dibaca dari
environment variable TELEGRAM_BOT_TOKEN.

Dibuat untuk tutorial YouTube "Bikin Bot Telegram Sendiri dari HP"
(channel Bu Ah). Kode dibuat dengan bantuan AI Muse, lalu diperiksa.
"""

import os

from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    ContextTypes,
)

FILE_CATATAN = os.path.join(os.path.dirname(os.path.abspath(__file__)), "catatan.txt")
PANJANG_MAKS_CATATAN = 200  # karakter per catatan


def baca_catatan() -> list:
    """Baca semua catatan; kalau file belum ada, anggap kosong."""
    if not os.path.exists(FILE_CATATAN):
        return []
    with open(FILE_CATATAN, encoding="utf-8") as f:
        return [baris.rstrip("\n") for baris in f if baris.strip()]


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "Halo! Saya bot catatan.\n"
        "Ketik /help untuk melihat perintah yang tersedia."
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "Perintah yang tersedia:\n"
        "/start — sapaan pembuka\n"
        "/help — bantuan ini\n"
        "/catat <isi> — simpan catatan, mis. /catat beli pulsa besok\n"
        "/lihat — tampilkan semua catatan\n"
        "/hapus — hapus semua catatan"
    )


async def catat(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Simpan satu catatan baru ke catatan.txt."""
    isi = " ".join(context.args).strip()
    if not isi:
        await update.message.reply_text(
            "Cara pakai: /catat beli pulsa besok pagi"
        )
        return
    if len(isi) > PANJANG_MAKS_CATATAN:
        await update.message.reply_text(
            "Catatannya terlalu panjang (maksimal 200 karakter)."
        )
        return
    with open(FILE_CATATAN, "a", encoding="utf-8") as f:
        f.write(isi.replace("\n", " ") + "\n")
    await update.message.reply_text(f"Dicatat: {isi}")


async def lihat(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Tampilkan semua catatan yang tersimpan."""
    catatan = baca_catatan()
    if not catatan:
        await update.message.reply_text("Belum ada catatan.")
        return
    daftar = "\n".join(f"{i}. {isi}" for i, isi in enumerate(catatan, start=1))
    await update.message.reply_text(f"Catatan kalian:\n{daftar}")


async def hapus(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Kosongkan file catatan (tidak bisa dikembalikan)."""
    open(FILE_CATATAN, "w", encoding="utf-8").close()
    await update.message.reply_text("Semua catatan sudah dihapus.")


def main() -> None:
    token = os.environ.get("TELEGRAM_BOT_TOKEN")
    if not token:
        raise SystemExit(
            "TELEGRAM_BOT_TOKEN belum diatur. Jalankan dulu:\n"
            "export TELEGRAM_BOT_TOKEN=<token bot kalian>"
        )
    app = ApplicationBuilder().token(token).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("catat", catat))
    app.add_handler(CommandHandler("lihat", lihat))
    app.add_handler(CommandHandler("hapus", hapus))
    app.run_polling()


if __name__ == "__main__":
    main()
