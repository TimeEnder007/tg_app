from telegram import Update, WebAppInfo, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, ContextTypes

# ===== НАСТРОЙКИ =====
BOT_TOKEN = "8742839663:AAGJIUOjj9IEOYxcFUvcEdQj8QeVK9Vbi6w"
WEBAPP_URL = "https://finley-noninformational-janean.ngrok-free.dev/frontend/"

# ===== /start =====
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    name = user.first_name or "друг"

    # Кнопка открытия Mini App
    keyboard = [[
        InlineKeyboardButton(
            text="🚀 Начать собеседование",
            web_app=WebAppInfo(url=WEBAPP_URL)
        )
    ]]
    markup = InlineKeyboardMarkup(keyboard)

    await update.message.reply_text(
        f"👋 Привет, {name}!\n\n"
        f"Я — AI-интервьюер для Frontend разработчиков 🤖\n\n"
        f"Проверю твои знания по:\n"
        f"• HTML / CSS\n"
        f"• JavaScript / TypeScript\n"
        f"• React / Vue\n"
        f"• Архитектура и паттерны\n\n"
        f"Выбери уровень и начнём 👇",
        reply_markup=markup
    )

# ===== ЗАПУСК =====
def main():
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))

    print("✅ Бот запущен! Напиши /start в Telegram")
    app.run_polling()

if __name__ == "__main__":
    main()