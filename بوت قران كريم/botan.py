import telebot
from telebot.types import *
import time
TOKEN= '6601323219:AAHd2di7cKZH33fj6SVPQ-bp6hJrwTy1cNU'

bot_qean = telebot.TeleBot(TOKEN)
@bot_qean.message_handler(commands=['start'])
def message_handler(message):
    chat_id = message.from_user.id
    if message.text.startswith('/start'):
        ms =bot_qean.send_message(chat_id,"مرحبا بك في البوت ارسل توكن البوت لي يتم تفعيله :")
        bot_qean.register_next_step_handler(ms, bot_tosl)
def bot_tosl(message):
    chat_id = message.from_user.id
    token = message.text
    BOT_TOKEN = token
    bot = telebot.TeleBot(BOT_TOKEN)
    admin_chat_id = 984370413

    # متغير عالمي للتحكم في حالة تشغيل البوت
    forwarded_messages = {}
    # معالجة الأوامر
    @bot.message_handler(commands=["start", "helpadmin", "myid", "sand"])
    def send_welcome(message):
        global user_id
        first_name = message.from_user.first_name
        last_name = message.from_user.last_name
        if last_name:
            full_name = f"{first_name} {last_name}"
        else:
            full_name = first_name
        admin_chat = bot.get_chat(admin_chat_id)   

        first_name_admin = admin_chat.first_name
        last_name_admin = admin_chat.last_name
        if last_name_admin:
            full_name_admin = f"{first_name_admin} {last_name_admin}"
        else:
            full_name_admin = first_name_admin  
        if message.text.startswith('/start'):
            bot.reply_to(message, f"مرحبا بك في بوت توصل، {full_name_admin}\nارسل اي رساله رح توصلني ✅ \n مطور ومبرمج البوت 👨‍💻🤍 \n [{last_name_admin}](https://t.me/ko_2s) \n *يمكنك طلب اي بوت يمكن برمجته *[هنا](https://wa.me/218918490176)👨‍💻💬.", parse_mode='Markdown')
        elif message.text.startswith('/helpadmin'):
            user_username = message.from_user.username if message.from_user.username else "بدون يوزر"
            bot.reply_to(message, f'مرحبا يا :\t {full_name} \n\tيوزرك : {"@" + user_username}\t\nسوف يتم التوصل معك عن قريب، اذا كان الامر ضروري فلا تتردد في التوصل معي @ko_2s 👨‍💻💬')
        elif message.text.startswith('/myid'):
            user_id = message.from_user.id
            bot.reply_to(message, f"*YOUR ID* : `{user_id}`", parse_mode='Markdown')

# معالجة الرسائل العامة
    @bot.message_handler(func=lambda message: True)
    def forward_message(message):
        first_name = message.from_user.first_name
        last_name = message.from_user.last_name
        if last_name:
            full_name = f"{first_name} {last_name}"
        else:
            full_name = first_name

        if message.chat.id == admin_chat_id:
                if message.reply_to_message and message.reply_to_message.message_id in forwarded_messages:
                    # الحصول على معرف المستخدم الأصلي
                    original_user_id = forwarded_messages[message.reply_to_message.message_id]
                    # إرسال الرد إلى المستخدم الأصلي
                    bot.send_message(original_user_id,message.text)
                else:
                    bot.send_message(message.chat.id, "يرجى الرد على رسالة محولة.")
        else:
            forwarded_message = bot.forward_message(admin_chat_id, message.chat.id, message.message_id)
            forwarded_messages[forwarded_message.message_id] = message.chat.id
            user_id = message.from_user.id
            user_username = message.from_user.username if message.from_user.username else "بدون يوزر"
            msg_text = (
                f"مرحبا يا admin 👨‍💻🤍\n"
                f"𝑵𝒶𝓂𝑒: {full_name} \n"
                f"𝑼𝒔𝒆𝒓: {'@' + user_username}\n"
                f"𝑰𝑫: {user_id}\n"
                f"قام بي أرسال :\t{message.text}"
            )
            # إرسال رسالة إلى المسؤول
            bot.send_message(admin_chat_id, msg_text,)
            bot.send_chat_action(message.from_user.id, "typing")

            

            # إرسال رسالة تأكيد إلى المستخدم
            if not message.text.startswith(('/start', '/helpadmin', '/myid')):
                time.sleep(3)
                bot.reply_to(message, "تم إرسال رسالتك إلى المطور، وسنقوم بالرد عليك قريبًا. ✅")


    bot.infinity_polling()            


       
bot_qean.polling()
