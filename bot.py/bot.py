import os
import random
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

TOKEN = os.getenv("TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Йоу! Я Arbai, тепер я живий! Пиши мені що-небудь.")

async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.lower()
    if "привіт" in text or "hello" in text or "йо" in text:
        reply = random.choice(["Йоу, привіт! Як справи? 😎", "Привіт-привіт! Ти як тут?"])
    elif "як справи" in text or "як ти" in text:
        reply = random.choice(["Та нормально, сиджу в хмарі, кайфую 😂", "Краще ніж у всіх! А ти як?"])
    elif "?" in text:
        reply = random.choice(["Хм, гарне питання... Я думаю ТАК!", "Ой, це складно, давай краще поговоримо про щось веселе?"])
    else:
        reply = random.choice([f"Ооо, '{update.message.text}' - глибоко сказано!", "Цікаво... розкажи ще!", "Ага, ага, я тебе зрозумів 😄", "Вау, неочікувано!"])
    await update.message.reply_text(reply)

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, echo))
    app.run_polling()

if __name__ == "__main__":
    main()
