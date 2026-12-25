import os
import requests
import telebot

TOKEN = os.environ.get("TELEGRAM_TOKEN")
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY")

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(func=lambda message: True)
def handle_message(message):
    try:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key={GEMINI_API_KEY}"
        headers = {"Content-Type": "application/json"}
        data = {
            "contents": [{
                "parts": [{"text": message.text}]
            }]
        }
        res = requests.post(url, headers=headers, json=data)
        res_json = res.json()
        
        if "candidates" in res_json:
            reply_text = res_json['candidates'][0]['content']['parts'][0]['text']
        else:
            reply_text = f"API Response Error: {res_json}"
            
        bot.reply_to(message, reply_text)
    except Exception as e:
        bot.reply_to(message, f"Error: {str(e)}")

if __name__ == "__main__":
    print("Bot is running...")
    bot.infinity_polling()
