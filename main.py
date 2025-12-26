import telebot
import threading
import time

TOKEN = "7978472983:AAFrM_-2meRTTDXQ3RQkDItoAgTQifdYzYE"
bot = telebot.TeleBot(TOKEN)

DAILY_GOAL = 2000
user_data = {}


def reminder_loop(chat_id):
    while True:
        hours = user_data[chat_id]["interval"]
        time.sleep(hours * 3600)
        bot.send_message(chat_id, "💧 Напоминание: выпей стакан воды!")


@bot.message_handler(commands=['start'])
def start(message):
    chat_id = message.chat.id
    user_data[chat_id] = {
        "water": 0,
        "interval": 1
    }
    bot.send_message(
        chat_id,
        "💧 Умное напоминание о воде\n\n"
        "Команды:\n"
        "/setreminder 2 — напоминание каждые 2 часа\n"
        "/drank 300 — выпил 300 мл\n"
        "/status — статус воды"
    )


@bot.message_handler(commands=['setreminder'])
def set_reminder(message):
    chat_id = message.chat.id
    try:
        hours = int(message.text.split()[1])
        user_data[chat_id]["interval"] = hours

        thread = threading.Thread(
            target=reminder_loop,
            args=(chat_id,),
            daemon=True
        )
        thread.start()

        bot.send_message(chat_id, f"⏰ Напоминание каждые {hours} час(а)")
    except:
        bot.send_message(chat_id, "❌ Пример: /setreminder 2")


@bot.message_handler(commands=['drank'])
def drank(message):
    chat_id = message.chat.id
    try:
        amount = int(message.text.split()[1])
        user_data[chat_id]["water"] += amount
        bot.send_message(chat_id, f"✅ Выпито {amount} мл")
    except:
        bot.send_message(chat_id, "❌ Пример: /drank 300")


@bot.message_handler(commands=['status'])
def status(message):
    chat_id = message.chat.id
    drank = user_data[chat_id]["water"]
    remaining = DAILY_GOAL - drank

    if remaining > 0:
        bot.send_message(chat_id, f"💧 Осталось выпить {remaining} мл")
    else:
        bot.send_message(chat_id, "🎉 Норма воды выполнена!")


bot.polling()