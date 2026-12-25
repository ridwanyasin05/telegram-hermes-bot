import os
import telebot
from google import genai
from google.genai import types

TOKEN = os.environ.get("TELEGRAM_TOKEN")
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY")

bot = telebot.TeleBot(TOKEN)
client = genai.Client(api_key=***

@bot.message_handler(func=lambda message: True)
def handle_message(message):
    try:
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=message.text,
        )
        bot.reply_to(message, response.text)
    except Exception as e:
        # Coba fallback ke gemini-1.5-flash jika model utama gagal
        try:
            response = client.models.generate_content(
                model='gemini-1.5-flash',
                contents=message.text,
            )
            bot.reply_to(message, response.text)
        except Exception as e2:
            bot.reply_to(message, f"Error: {str(e2)}")

if __name__ == "__main__":
    print("Bot is running...")
    bot.infinity_polling()
