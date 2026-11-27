"""Bot Telegram latihan 1: menjawab sapaan.

Bot ini membalas sapaan sesuai sapaannya: "halo" dibalas halo juga,
"selamat pagi" dibalas selamat pagi juga, dan seterusnya. Kalau pesannya
bukan sapaan, bot menjawab dengan sopan bahwa ia belum mengerti.

Jalankan dari Termux (atau terminal apa pun):
    export TELEGRAM_BOT_TOKEN=<token bot kalian>
    python3 bot_sapaan.py

Token TIDAK PERNAH ditulis di dalam file ini. Token dibaca dari
environment variable TELEGRAM_BOT_TOKEN. Jangan bagikan token kalian
ke siapa pun, dan jangan commit token ke repo mana pun.

Dibuat untuk tutorial YouTube "Bikin Bot Telegram Sendiri dari HP"
(channel Bu Ah). Kode dibuat dengan bantuan AI Muse, lalu diperiksa.
"""

import os

from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    ContextTypes,
    MessageHandler,
    filters,
)

BALASAN_SAPAAN = [
    ("selamat pagi", "Selamat pagi juga! Semoga harimu menyenangkan."),
    ("selamat siang", "Selamat siang juga! Jangan lupa makan siang."),
    ("selamat sore", "Selamat sore juga! Semoga harimu menyenangkan."),
    ("selamat malam", "Selamat malam juga! Jangan lupa istirahat."),
    ("terima kasih", "Sama-sama, senang bisa membantu."),
]

JAWABAN_DEFAULT = (
    "Maaf, saya baru bisa membalas sapaan dan perintah /help. "
    "Coba sapa saya dengan halo atau selamat pagi."
)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Menjawab perintah /start."""
    await update.message.reply_text(
        "Halo! Saya bot pertama kalian. "
        "Ketik /help untuk melihat perintah yang tersedia."
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Menjawab perintah /help."""
    await update.message.reply_text(
        "Perintah yang tersedia:\n"
        "/start — sapaan pembuka\n"
        "/help — bantuan ini\n\n"
        "Atau sapa saya langsung: halo, selamat pagi, selamat malam."
    )


async def sapaan(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Membalas pesan teks biasa sesuai sapaan yang dikandungnya."""
    text = (update.message.text or "").lower()
    kata = text.split()
    # Sapaan yang panjang diperiksa dulu, supaya tidak salah tangkap.
    for kunci, balasan in BALASAN_SAPAAN:
        if kunci in text:
            await update.message.reply_text(balasan)
            return
    if "halo" in kata or "hai" in kata:
        await update.message.reply_text("Halo juga! Ada yang bisa saya bantu?")
        return
    await update.message.reply_text(JAWABAN_DEFAULT)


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
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, sapaan))
    app.run_polling()


if __name__ == "__main__":
    main()
