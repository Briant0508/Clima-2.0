import requests
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

# 🔑 Reemplaza estos valores con los tuyos
WEATHER_API_KEY = '52f14e8f0eb7913feadba4c598717ebd'
TELEGRAM_TOKEN = '8203525766:AAEXu2gDJK2RFrrwiAQ-vFlvEE7E8jJ9mw0'

# 📡 Función que obtiene el clima
async def clima(update: Update, context: ContextTypes.DEFAULT_TYPE):
    ciudad = ' '.join(context.args)
    if not ciudad:
        await update.message.reply_text("Por favor, dime una ciudad. Ejemplo: /clima Madrid")
        return

    url = f"http://api.openweathermap.org/data/2.5/weather?q={ciudad}&appid={WEATHER_API_KEY}&units=metric&lang=es"
    response = requests.get(url).json()

    if response.get("cod") != 200:
        await update.message.reply_text("No pude encontrar esa ciudad.")
        return

    temp = response["main"]["temp"]
    desc = response["weather"][0]["description"]
    await update.message.reply_text(f"🌤️ El clima en {ciudad} es {desc} con {temp}°C.")

# 🚀 Configuración del bot
app = ApplicationBuilder().token(TELEGRAM_TOKEN).build()
app.add_handler(CommandHandler("clima", clima))
app.run_polling()