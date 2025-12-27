import telebot 
 
bot = telebot.TeleBot("8193822823:AAFZBRpFxZomgrmkSMMLHAYZmJWAqQ7jptg")

def repeat (word,count):
     return (word + "") * count 


@bot.message_handler(commands=['start'])
def start_send(message):
      bot.send_message(message.chat.id, "напишите /povtor для начала запуска комманды.")

@bot.message_handler(commands=['povtor'])
def repeat_1(message):
    parts = message.text.split(maxsplit=2)
    if len(parts) < 3:
         bot.send_message(message.chat.id, "Использование: /povtor слово количество")   
         return 
    word = parts[1]
    count = int(parts[2])

    repeated = repeat(word,count)
    bot.send_message(message.chat.id, f"повторено:\n{repeated}")


print("Бот запущен...")
bot.polling()