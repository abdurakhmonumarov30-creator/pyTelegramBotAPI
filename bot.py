import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

TOKEN = "9070709218:AAHcGNLHsij3Qk94sJjkO7pG0Cw0XmntIvk"

KINOLAR = {
    "1": {
        "nomi": "Uyda yolg'iz (Home Alone)",
        "yil": "1990",
        "reyting": "8.3/10",
        "tavsif": "Kevin bayram vaqtida uyda yolg'iz qolib ketadi va uyni o'g'rilardan himoya qilishi kerak bo'ladi.",
        "rasm": "https://m.media-amazon.com/images/M/MV5BMzFkM2YwOTQtYzk2Mi00N2VlLWE3NTItN2YwNDg1YmY0ZDNmXkEyXkFqcGdeQXVyMTMxODk2OTU@._V1_.jpg",
        "youtube": "https://www.youtube.com/watch?v=jEDaVHmw7r4",
        "kinopoisk": "https://www.kinopoisk.ru/film/8124/"
    },
    "2": {
        "nomi": "Interstellar",
        "yil": "2014",
        "reyting": "8.7/10",
        "tavsif": "Yer sayyorasi inqirozga yuz tutganda, fazogirlar yangi sayyora izlab koinotga yo'l oladilar.",
        "rasm": "https://m.media-amazon.com/images/M/MV5BZjdkOTU3MDktN2IxOS00OGEyLWFmMjktY2FiMmZkNWIyODZiXkEyXkFqcGdeQXVyMTMxODk2OTU@._V1_.jpg",
        "youtube": "https://www.youtube.com/watch?v=zSWdZVtXT7E",
        "kinopoisk": "https://www.kinopoisk.ru/film/258687/"
    }
}

bot = telebot.TeleBot(TOKEN, parse_mode="HTML")


@bot.message_handler(commands=["start"])
def start_handler(message):
    bot.send_message(
        message.chat.id,
        "🎬 <b>Kino Katalog botga xush kelibsiz!</b>\n\n"
        "Kod yuboring (masalan: <code>1</code> yoki <code>2</code>)."
    )


@bot.message_handler(func=lambda message: True)
def kino_handler(message):
    kod = message.text.strip()

    if kod in KINOLAR:
        kino = KINOLAR[kod]

        tugmalar = InlineKeyboardMarkup()
        tugmalar.add(InlineKeyboardButton(text="▶️ YouTube'da ko'rish", url=kino["youtube"]))
        tugmalar.add(InlineKeyboardButton(text="🎬 Kinopoisk'da ko'rish", url=kino["kinopoisk"]))

        caption = (
            f"🎬 <b>{kino['nomi']}</b> ({kino['yil']})\n"
            f"⭐️ <b>Reyting:</b> {kino['reyting']}\n\n"
            f"📝 {kino['tavsif']}"
        )

        bot.send_message(
            chat_id=message.chat.id,
            text=caption,
            reply_markup=tugmalar
        )

        try:
            bot.send_photo(
                chat_id=message.chat.id,
                photo=kino["rasm"]
            )
        except Exception:
            pass
    else:
        bot.send_message(
            message.chat.id,
            "😔 Bunday kodli kino topilmadi. <code>1</code> yoki <code>2</code> yuborib ko'ring."
        )


print("Bot ishga tushdi...")
bot.infinity_polling(timeout=10, long_polling_timeout=10, skip_pending=True)
