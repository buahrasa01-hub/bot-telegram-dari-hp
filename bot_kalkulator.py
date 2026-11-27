"""Bot Telegram latihan 2: kalkulator dengan parser aman.

Kirim /hitung 2+3 atau kirim "2+3" langsung, bot menjawab hasilnya.
Hanya angka dan operator + - * / % ** ( ) yang diizinkan.

PENTING — kenapa tidak pakai eval():
eval() menjalankan kode Python apa pun yang tertulis di pesan. Orang
iseng bisa mengirim perintah yang membaca atau menghapus file di HP
kalian, dan eval akan menjalankannya. Karena itu bot ini memakai
parser aman berbasis modul ast: ekspresi dipecah menjadi angka dan
operator, lalu dihitung langkah demi langkah. Apa pun selain angka
dan operator yang diizinkan langsung ditolak.

Jalankan dari Termux (atau terminal apa pun):
    export TELEGRAM_BOT_TOKEN=<token bot kalian>
    python3 bot_kalkulator.py

Token TIDAK PERNAH ditulis di dalam file ini. Token dibaca dari
environment variable TELEGRAM_BOT_TOKEN.

Dibuat untuk tutorial YouTube "Bikin Bot Telegram Sendiri dari HP"
(channel Bu Ah). Kode dibuat dengan bantuan AI Muse, lalu diperiksa.
"""

import ast
import operator
import os
import re

from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    ContextTypes,
    MessageHandler,
    filters,
)

PANJANG_MAKS = 100  # karakter; ekspresi lebih panjang ditolak

# Operator yang diizinkan, dan fungsinya masing-masing.
OPERATOR = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos,
}

# Pesan biasa hanya dianggap hitungan kalau isinya angka, spasi,
# dan operator saja — jadi "halo" tidak pernah sampai ke parser.
POLA_HITUNGAN = re.compile(r"^[0-9+\-*/%().\s]+$")


def _hitung_node(node: ast.AST):
    """Hitung satu simpul ast; tolak apa pun yang bukan angka/operator."""
    if isinstance(node, ast.Expression):
        return _hitung_node(node.body)
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
        return node.value
    if isinstance(node, ast.BinOp) and type(node.op) in OPERATOR:
        kiri = _hitung_node(node.left)
        kanan = _hitung_node(node.right)
        if isinstance(node.op, ast.Pow) and abs(kanan) > 10:
            raise ValueError("pangkat terlalu besar (maksimal 10)")
        return OPERATOR[type(node.op)](kiri, kanan)
    if isinstance(node, ast.UnaryOp) and type(node.op) in OPERATOR:
        return OPERATOR[type(node.op)](_hitung_node(node.operand))
    raise ValueError("bagian ini tidak diizinkan")


def hitung(ekspresi: str):
    """Hitung ekspresi aritmetika sederhana dengan parser aman."""
    ekspresi = ekspresi.strip()
    if not ekspresi:
        raise ValueError("ekspresinya kosong")
    if len(ekspresi) > PANJANG_MAKS:
        raise ValueError("ekspresi terlalu panjang (maksimal 100 karakter)")
    pohon = ast.parse(ekspresi, mode="eval")
    return _hitung_node(pohon)


def _format_hasil(hasil):
    """Tampilkan bilangan bulat tanpa koma desimal, mis. 5 bukan 5.0."""
    if isinstance(hasil, float) and hasil.is_integer():
        return str(int(hasil))
    return str(hasil)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "Halo! Saya bot kalkulator.\n"
        "Kirim /hitung 2+3 atau kirim 2+3 langsung, "
        "saya jawab hasilnya."
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "Perintah yang tersedia:\n"
        "/start — sapaan pembuka\n"
        "/help — bantuan ini\n"
        "/hitung <ekspresi> — hitung, mis. /hitung 12*4\n\n"
        "Operator yang bisa dipakai: + - * / % ** dan kurung ().\n"
        "Pembagian dengan nol tidak bisa dihitung."
    )


async def perintah_hitung(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Menjawab perintah /hitung <ekspresi>."""
    ekspresi = " ".join(context.args)
    if not ekspresi:
        await update.message.reply_text(
            "Cara pakai: /hitung 2+3  (contoh: /hitung 12*4)"
        )
        return
    try:
        hasil = hitung(ekspresi)
    except ZeroDivisionError:
        await update.message.reply_text(
            "Pembagian dengan nol tidak bisa dihitung."
        )
    except (ValueError, SyntaxError):
        await update.message.reply_text(
            "Maaf, saya hanya bisa menghitung angka dengan "
            "operator + - * / % ** dan kurung ()."
        )
    else:
        await update.message.reply_text(
            f"{ekspresi} = {_format_hasil(hasil)}"
        )


async def hitung_pesan_biasa(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Menghitung pesan biasa yang isinya hanya ekspresi hitungan."""
    text = update.message.text or ""
    if not POLA_HITUNGAN.match(text):
        await update.message.reply_text(
            "Maaf, saya hanya bisa menghitung ekspresi angka. "
            "Coba kirim mis. 2+3, atau ketik /help."
        )
        return
    try:
        hasil = hitung(text)
    except ZeroDivisionError:
        await update.message.reply_text(
            "Pembagian dengan nol tidak bisa dihitung."
        )
    except (ValueError, SyntaxError):
        await update.message.reply_text(
            "Maaf, ekspresi itu tidak bisa saya hitung."
        )
    else:
        await update.message.reply_text(
            f"{text.strip()} = {_format_hasil(hasil)}"
        )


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
    app.add_handler(CommandHandler("hitung", perintah_hitung))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, hitung_pesan_biasa))
    app.run_polling()


if __name__ == "__main__":
    main()
