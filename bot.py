import requests
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
TOKEN = "your_token_here"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 Привет! Я Travel Helper — твой помощник в путешествиях.\n\n"
        "Вот что я умею:\n"
        "/start — Главное меню\n"
        "/checklist — чек-лист для поездки\n"
        "/tips — советы опытного guest relations специалиста\n"
        "/questions — что спросить у отеля при бронировании\n"
        "/rights — права гостя в отеле\n"
        "/weather — погода в любом городе мира\n"
        "/places — интересные места в городе\n"
        "/currency — курс валюты к рублю\n"
    )

async def checklist(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📋 Чек-лист для поездки:\n\n"
        "📄 Документы:\n"
        "☐ Паспорт\n"
        "☐ Виза (если нужна)\n"
        "☐ Страховка\n"
        "☐ Распечатка брони отеля\n\n"
        "💳 Финансы:\n"
        "☐ Банковская карта\n"
        "☐ Наличные в местной валюте\n\n"
        "🧳 Вещи:\n"
        "☐ Зарядки для устройств\n"
        "☐ Переходник для розеток\n"
        "☐ Базовая аптечка"
    )

async def tips(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "💡 Советы от guest relations специалиста:\n\n"
        "🔑 При заселении:\n"
        "• Попросите номер подальше от лифта — будет тише\n"
        "• Уточните время позднего выезда сразу — часто дают бесплатно\n"
        "• Проверьте номер при заселении: свет, сантехника, кондиционер\n\n"
        "🍳 Во время проживания:\n"
        "• Завтрак включён? Уточните время и место\n"
        "• Сейф в номере — используйте для документов и наличных\n"
        "• Консьерж знает лучшие местные рестораны — спрашивайте!"
    )

async def questions(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "❓ Что спросить у отеля при бронировании:\n\n"
        "• Включён ли завтрак в стоимость?\n"
        "• Есть ли парковка и платная ли она?\n"
        "• Возможен ли ранний заезд или поздний выезд?\n"
        "• Какое расстояние до центра / аэропорта?\n"
        "• Есть ли трансфер от аэропорта?\n"
        "• Принимают ли карты или только наличные?\n"
        "• Какая политика отмены бронирования?"
    )

async def rights(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "⚖️ Права гостя в отеле:\n\n"
        "• Вы вправе получить номер, соответствующий брони\n"
        "• При несоответствии номера — просите замену\n"
        "• Отель обязан хранить ваши вещи в сейфе на ресепшн\n"
        "• Вы можете потребовать книгу жалоб\n"
        "• При овербукинге отель обязан найти альтернативное размещение\n"
        "• Чек об оплате — ваше право, всегда требуйте его"
    )

async def weather(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text(
            "🌤 Напиши название города после команды.\n"
            "Например: /weather Москва"
        )
        return

    city = " ".join(context.args)
    url = f"https://wttr.in/{city}?format=3&lang=ru&m"

    try:
        response = requests.get(url, timeout=5)
        await update.message.reply_text(f"🌍 Погода в {city}:\n{response.text}")
    except Exception as e:
        await update.message.reply_text("❌ Не удалось получить погоду. Проверь название города.")

async def places(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text(
            "🗺 Напиши название города после команды.\n"
            "Например: /places Париж"
        )
        return

    city = " ".join(context.args)
    query = f"что посмотреть в {city}".replace(" ", "+")
    google_url = f"https://www.google.com/search?q={query}"
    tripadvisor_url = f"https://www.tripadvisor.ru/Search?q={city}"

    text = (
        f"🗺 Интересные места в городе {city}:\n\n"
        f"🔍 [Что посмотреть — Google](https://www.google.com/search?q={query})\n"
        f"🗺 [Карта достопримечательностей](https://www.google.com/maps/search/достопримечательности+{city})\n\n"
        f"_Нажми на ссылку — откроется нужная страница!_"
    )

    await update.message.reply_text(text, parse_mode="Markdown")

async def currency(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text(
            "💱 Напиши код валюты после команды.\n"
            "Например: /currency USD\n\n"
            "Популярные коды:\n"
            "USD — доллар США\n"
            "EUR — евро\n"
            "GBP — британский фунт\n"
            "CNY — китайский юань\n"
            "TRY — турецкая лира\n"
            "THB — тайский бат\n"
            "EGP — египетский фунт\n"
            "AED — дирхам ОАЭ"
        )
        return

    code = context.args[0].upper()

    try:
        url = f"https://api.exchangerate.fun/latest?base={code}"
        response = requests.get(url, timeout=5)
        data = response.json()

        rub = data["rates"].get("RUB")
        if not rub:
            await update.message.reply_text(
                f"❌ Валюта {code} не найдена. Проверь код и попробуй снова."
            )
            return

        await update.message.reply_text(
            f"💱 Курс валют:\n\n"
            f"1 {code} = {rub:.2f} ₽\n\n"
            f"_Данные обновляются ежечасно_",
            parse_mode="Markdown"
        )

    except Exception as e:
        await update.message.reply_text(f"❌ Ошибка: {e}")

if __name__ == "__main__":
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("checklist", checklist))
    app.add_handler(CommandHandler("tips", tips))
    app.add_handler(CommandHandler("questions", questions))
    app.add_handler(CommandHandler("rights", rights))
    app.add_handler(CommandHandler("weather", weather))
    app.add_handler(CommandHandler("places", places))
    app.add_handler(CommandHandler("currency", currency))
    print("Бот запущен...")
    app.run_polling()