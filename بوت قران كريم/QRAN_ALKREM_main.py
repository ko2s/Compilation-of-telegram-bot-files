import telebot
import threading
from dotenv import load_dotenv
from telebot.types import *
import os
import time
import openpyxl
from botn import botn_sor,Qran,mhlomat,page_non,bitn,mp3,name_the_man,link_the_mp3,man_mp3
import json

load_dotenv()
TOKEN_QRAN = os.getenv('BOT_TOKEN_QRAN')

bot_qean = telebot.TeleBot(TOKEN_QRAN)
coun = 0
ent=0
bat1 =[] ; lengosh1= []
buttons = []
tsbehe  = {
    1 : "سبحان الله",
    2 : "الحمدلله",
    3 : "لا اله الا الله"
}
buttonk = []
buttonk1 = []
man_the=[]
selected_tsbeh = [] 
def redback(message):
    global markup

    markup = ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)

    # إنشاء الأزرار
    button1 = KeyboardButton('التسبيح')
    button2 = KeyboardButton('قراءة القران الكريم')
    button3 = KeyboardButton('عن النبي ')
    button4 = KeyboardButton('اذكار الصباح والمساء')
    button5 = KeyboardButton('فتوي')


    # إضافة الأزرار إلى لوحة المفاتيح
    markup.add(button1, button2)
    markup.add(button3, button4)
    markup.add(button5)

    # إرسال الرسالة مع لوحة المفاتيح
    #str = bot_qean.send_message(message,"مرحبا بك في بوت القراءة الكريم \n اختر احد الاقسام : ",reply_markup=markup)
workbook = openpyxl.load_workbook("op.xlsx")
sheet1  = workbook['ورقة1']
def asam_alsor():
    for i in range(1,116):
        name_sor = (sheet1.cell(row=i, column= 2).value)


def trteb_sor():
    for i in range(1,116):
        print(sheet1.cell(row=i, column= 1).value)

def noah_alsor():
    for i in range(1,116):
        print(sheet1.cell(row=i, column= 3).value)
   
def add_aetha():
    for i in range(1,116):
        print(sheet1.cell(row=i, column= 4).value)

def alsfha():
    for i in range(1,116):
        print(sheet1.cell(row=i, column= 5).value)

@bot_qean.message_handler(commands=['start'])
def message_handler(message):
    chat_id = message.from_user.id
    if message.text.startswith('/start'):
        redback(message)
        bot_qean.send_message(chat_id,"مرحبا بك في بوت القراءة الكريم \n اختر احد الاقسام : ",reply_markup=markup)

def generate_tsbeh_markup():
    keyboard = InlineKeyboardMarkup()
    for key, value in tsbehe.items():
        if value not in selected_tsbeh:  # عرض التسبيحات التي لم يتم اختيارها بعد
            btn = InlineKeyboardButton(text=value, callback_data=f'tsbeh{key}')
            keyboard.add(btn)
    btn_back = InlineKeyboardButton(text="رجوع", callback_data='rgoa')  
    keyboard.add(btn_back)      
    return keyboard
        
@bot_qean.message_handler(func=lambda message: True)
def handle_all_messages(message):
    global buttons
    text = message.text
    chat_id = message.from_user.id
    if message.text == "التسبيح":
        markup = ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)
        button1 = KeyboardButton('الرجوع الي القائمة')
        button2 = KeyboardButton('بداء التسبيح')
        markup.add(button1, button2)
        bot_qean.send_message(chat_id,"اختر من احد الخيارت الاتيه :",reply_markup=markup)
    elif  message.text == "الرجوع الي القائمة":
        markup = ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)

    # إنشاء الأزرار
        button1 = KeyboardButton('التسبيح')
        button2 = KeyboardButton('قراءة القران الكريم')
        button3 = KeyboardButton('عن النبي ')
        button4 = KeyboardButton('اذكار الصباح والمساء')
        button5 = KeyboardButton('فتوي')


        # إضافة الأزرار إلى لوحة المفاتيح
        markup.add(button1, button2)
        markup.add(button3, button4)
        markup.add(button5)
        bot_qean.send_message(chat_id,"اختر من احد الخيارت الاتيه :",reply_markup=markup)
    elif  message.text == "بداء التسبيح":
        keyboard = telebot.types.InlineKeyboardMarkup()
        btn1 = telebot.types.InlineKeyboardButton(text="انواع التسبيح", callback_data='tsbehex')
        btn2 = telebot.types.InlineKeyboardButton(text="بداء التسبيح", callback_data='tsbehz')
        keyboard.add(btn1, btn2)
        bot_qean.send_message(chat_id, "*اختر احد من الاخيرات الاتيه*\nملاحظة: التسبيح الإلكتروني لا يغني عن التسبيح باليد.", reply_markup=keyboard, parse_mode='Markdown')    
    elif  message.text == 'قراءة القران الكريم':
        markup = ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)
        button1 = KeyboardButton('الرجوع الي القائمة')
        button2 = KeyboardButton("قراءة القران")
        button3 = KeyboardButton("سماع القران الكريم")
        button4 = KeyboardButton("قراءة القران الكريم pdf")
        markup.add(button1, button2)
        markup.add(button4, button3)
        bot_qean.send_message(chat_id,"اختر من احد الخيارت الاتيه :",reply_markup=markup)
    elif message.text == "سماع القران الكريم":
        buttons.clear()
        bat1 = []
        lengosh1 = []
        lengosh = message.from_user.language_code
        if lengosh == 'ar':
            language = "العربية 🇱🇾"
        else:
            language = "English 🇵🇰"   
        keyboard = InlineKeyboardMarkup()
        for i in range(2, 100):
            name_sor = sheet1.cell(row=i, column=2).value
              # تحويل الاسم إلى نص
            if name_sor:
                name_sor = str(name_sor)
            name_btan = str(f'mp{i}')
            # إنشاء زر جديد لكل سورة
            button = InlineKeyboardButton(text=f"*{name_sor}*", callback_data=name_btan,parse_mode='Markdown')
            buttons.append(button) # إضافة الزر إلى القائمة
            buttonk1.append(name_btan)

            # إذا تم تجميع 4 أزرار، يتم إضافتها إلى الكيبورد
            if len(buttons) == 4:
                keyboard.row(*buttons)
                buttons = []  # إعادة تعيين القائمة لتجميع مجموعة جديدة من الأزرار

        # إضافة أي أزرار متبقية أقل من 4 بعد انتهاء الدورة
        if buttons:
            keyboard.row(*buttons)

        # إرسال الرسالة مع الكيبورد
        button1 = InlineKeyboardButton(text="*التالي*", callback_data=f'altle1',parse_mode='Markdown')
        keyboard.add(button1)
        bot_qean.send_message(chat_id=chat_id, text=f"*اختر سورة من احد السور الاتيه :\n انت تستخدم اللغة : {language} *", reply_markup=keyboard,parse_mode='Markdown')

    elif message.text == "قراءة القران الكريم pdf":
        try:
            with open("Qranbookpdf.pdf", 'rb') as pdf:
                bot_qean.send_chat_action(chat_id,"UPLOAD_DOCUMENT")
                ms = bot_qean.send_message(chat_id,"قد يستغرق الامر وقت طويلا ...🕑")
                ks = bot_qean.send_sticker(chat_id,"CAACAgIAAxUAAWbjIux9-aKqRrqvPTCvn9of9H1RAAIjAAMoD2oUJ1El54wgpAY2BA")#CAACAgIAAxUAAWbjIux9-aKqRrqvPTCvn9of9H1RAAIjAAMoD2oUJ1El54wgpAY2BA
                bot_qean.send_document(chat_id, pdf, timeout=1000)
                bot_qean.delete_message(chat_id,ks.message_id)
                bot_qean.delete_message(chat_id,ms.message_id)
        except Exception as e :
            bot_qean.send_message(chat_id,"حدثت مشكلة في خوادم تلجرام الرجاء المحاولة مره أخرى")        

    elif message.text == "قراءة القران":
        bat1 = []
        lengosh1 = []

        page_non.clear()
        ent =0
        lengosh = message.from_user.language_code
        if lengosh == 'ar':
            language = "العربية 🇱🇾"
        else:
            language = "English 🇵🇰"    

        keyboard = InlineKeyboardMarkup()
        buttons = []  # قائمة مؤقتة لتجميع الأزرار

        for i in range(2, 100):
            name_sor = sheet1.cell(row=i, column=2).value
              # تحويل الاسم إلى نص
            if name_sor:
                name_sor = str(name_sor)
            name_btan = str(f'sor{i}')
            # إنشاء زر جديد لكل سورة
            button = InlineKeyboardButton(text=f"*{name_sor}*", callback_data=name_btan,parse_mode='Markdown')
            buttons.append(button) # إضافة الزر إلى القائمة
            buttonk.append(name_btan)

            # إذا تم تجميع 4 أزرار، يتم إضافتها إلى الكيبورد
            if len(buttons) == 4:
                keyboard.row(*buttons)
                buttons = []  # إعادة تعيين القائمة لتجميع مجموعة جديدة من الأزرار

        # إضافة أي أزرار متبقية أقل من 4 بعد انتهاء الدورة
        if buttons:
            keyboard.row(*buttons)

        # إرسال الرسالة مع الكيبورد
        button1 = InlineKeyboardButton(text="*التالي*", callback_data=f'altle',parse_mode='Markdown')
        keyboard.add(button1)
        bot_qean.send_message(chat_id=chat_id, text=f"*اختر سورة من احد السور الاتيه :\n انت تستخدم اللغة : {language} *", reply_markup=keyboard,parse_mode='Markdown')

@bot_qean.callback_query_handler(func=lambda call: call.data in ["tsbehex","alrt","algt","tsbehz","tsfer","rgoa","tsbeh","altle","alrle","altle1","alrle1"] or call.data in (buttonk or buttonk1))
def callback_query1(call):
    global coun, ent, bat1, lengosh1, page_non
    cox = 0
    chat_id = call.message.chat.id
    # إعادة تعيين القيم لضمان عدم استخدام البيانات القديمة
    for bat in buttonk:
        cox += 1
        if call.data == bat:
            bat1 = [bat]
            ent = 0
            lengosh = call.from_user.language_code
            lengosh1 = [lengosh]
            mhlmat = mhlomat(int(botn_sor.get(bat)), lengosh)
            text1 = Qran(int(botn_sor.get(bat)), lengosh)
            
            
            if len(page_non) == 1:
                mm = 0
                for x in text1:
                    if mm == 0:
                        nexn = x
                    else:
                        nexn = nexn + x    
                nexn = nexn + f"\n﴾{page_non[ent]}﴿"
                bot_qean.send_message(chat_id, f"*{nexn}*", parse_mode='Markdown')
                bot_qean.edit_message_text(chat_id=chat_id, message_id=call.message.message_id, text=f"*{mhlmat}*", parse_mode='Markdown')
                buttonk.clear()
                page_non.clear()
            
            elif len(page_non) > 1:
                keyboard = InlineKeyboardMarkup()
                button = InlineKeyboardButton(text="التالي", callback_data='algt')
                keyboard.add(button)
                message_K1 = f"{text1[ent]}\n{('\t'*5)}﴾{page_non[ent]}﴿"
                bot_qean.send_message(chat_id, f"*{message_K1}*", parse_mode='Markdown', reply_markup=keyboard)
                bot_qean.edit_message_text(chat_id=chat_id, message_id=call.message.message_id, text=f"*{mhlmat}*", parse_mode='Markdown')
                buttonk.clear()
    for bat in buttonk1:
        cox += 1
        if call.data == bat:
            bat1 = [bat]
            ent = 0
            lengosh = call.from_user.language_code
            lengosh1 = [lengosh]
            mhlmat = mhlomat(int(bitn.get(bat)), lengosh)
            print(mp3(int(bitn.get(bat)),lengosh))
            keyboard = InlineKeyboardMarkup()
            buttons = []  # قائمة مؤقتة لتجميع الأزرار

            for i in range(100):
                name_sor = name_the_man[i]
                name_btan = str(f'nam_man{i}')
                man_the.append(name_btan)
                # إنشاء زر جديد لكل سورة
                button = InlineKeyboardButton(text=f"*{name_sor}*", callback_data=name_btan,parse_mode='Markdown')
                buttons.append(button) # إضافة الزر إلى القائمة
                buttonk.append(name_btan)

                # إذا تم تجميع 4 أزرار، يتم إضافتها إلى الكيبورد
                if len(buttons) == 3:
                    keyboard.row(*buttons)
                    buttons = []  # إعادة تعيين القائمة لتجميع مجموعة جديدة من الأزرار

            # إضافة أي أزرار متبقية أقل من 4 بعد انتهاء الدورة
            if buttons:
                keyboard.row(*buttons)

            # إرسال الرسالة مع الكيبورد
            button1 = InlineKeyboardButton(text="*التالي*", callback_data=f'altle2',parse_mode='Markdown')
            keyboard.add(button1)
            bot_qean.edit_message_text(chat_id=chat_id, message_id=call.message.message_id, text=f"*{mhlmat}*", reply_markup=keyboard,parse_mode='Markdown')


    if call.data == "tsbehex":
        selected_tsbeh.clear()  # إعادة ضبط التسبيحات المختارة
        keyboard = generate_tsbeh_markup()
        bot_qean.edit_message_text(chat_id=chat_id, message_id=call.message.message_id, text = "اختر التسبيحة:", reply_markup=keyboard)
    elif call.data == "algt":
        ent+=1
        if (page_non[-1]) == page_non[ent] :
            mhlmat = mhlomat(int(botn_sor.get(bat1[0])), lengosh1[0])
            text1 = Qran(int(botn_sor.get(bat1[0])), lengosh1[0])
            keyboard = InlineKeyboardMarkup()
            button1 = InlineKeyboardButton(text="الرجوع", callback_data='alrt')
            keyboard.add(button1)
            try:    
                message_K1 = f"{text1[ent]}\n{("\t"*5)}﴾{page_non[ent]}﴿"
                bot_qean.edit_message_text(chat_id=chat_id, message_id=call.message.message_id, text=f"*{message_K1}*", parse_mode='Markdown', reply_markup=keyboard)
                buttonk.clear()
            except Exception as e :
                print(e)
        else:        
            mhlmat = mhlomat(int(botn_sor.get(bat1[0])), lengosh1[0])
            text1 = Qran(int(botn_sor.get(bat1[0])), lengosh1[0])
            keyboard = InlineKeyboardMarkup()
            button = InlineKeyboardButton(text="التالي", callback_data='algt')
            button1 = InlineKeyboardButton(text="الرجوع", callback_data='alrt')
            keyboard.add(button,button1)
            try:    
                message_K1 = f"{text1[ent]}\n{("\t"*5)}﴾{page_non[ent]}﴿"
                bot_qean.edit_message_text(chat_id=chat_id, message_id=call.message.message_id, text=f"*{message_K1}*", parse_mode='Markdown', reply_markup=keyboard)
                buttonk.clear()
            except Exception as e :
                print(e)
    elif call.data == "alrt":
        ent-=1
        if (page_non[0]) == page_non[ent] :
            mhlmat = mhlomat(int(botn_sor.get(bat1[0])), lengosh1[0])
            text1 = Qran(int(botn_sor.get(bat1[0])), lengosh1[0])
            keyboard = InlineKeyboardMarkup()
            button = InlineKeyboardButton(text="التالي", callback_data='algt')
            keyboard.add(button)
            try:    
                message_K1 = f"{text1[ent]}\n{("\t"*5)}﴾{page_non[ent]}﴿"
                bot_qean.edit_message_text(chat_id=chat_id, message_id=call.message.message_id, text=f"*{message_K1}*", parse_mode='Markdown', reply_markup=keyboard)
                buttonk.clear()
            except Exception as e :
                print(e)
        else:        
            mhlmat = mhlomat(int(botn_sor.get(bat1[0])), lengosh1[0])
            text1 = Qran(int(botn_sor.get(bat1[0])), lengosh1[0])
            keyboard = InlineKeyboardMarkup()
            button = InlineKeyboardButton(text="التالي", callback_data='algt')
            button1 = InlineKeyboardButton(text="الرجوع", callback_data='alrt')
            keyboard.add(button,button1)
            try:    
                message_K1 = f"{text1[ent]}\n{("\t"*5)}﴾{page_non[ent]}﴿"
                bot_qean.edit_message_text(chat_id=chat_id, message_id=call.message.message_id, text=f"*{message_K1}*", parse_mode='Markdown', reply_markup=keyboard)
                buttonk.clear()
            except Exception as e :
                print(e)
    elif call.data == "altle":
        keyboard = InlineKeyboardMarkup()
        buttons = []
        for i in range(100, 116):
            
            name_sor = sheet1.cell(row=i, column=2).value
            if name_sor:
                name_sor = str(name_sor)
                
            name_btan = str(f'sor{i}')
            # إنشاء زر جديد لكل سورة
            button = InlineKeyboardButton(text=f"*{name_sor}*", callback_data=f'sor{i}',parse_mode='Markdown')
            buttons.append(button) # إضافة الزر إلى القائمة
            buttonk.append(name_btan)

            # إذا تم تجميع 4 أزرار، يتم إضافتها إلى الكيبورد
            if len(buttons) == 4:
                keyboard.row(*buttons)
                buttons = []  # إعادة تعيين القائمة لتجميع مجموعة جديدة من الأزرار

        # إضافة أي أزرار متبقية أقل من 4 بعد انتهاء الدورة
        button1 = InlineKeyboardButton(text="*الرجوع*", callback_data=f'alrle',parse_mode='Markdown')
        keyboard.add(button1) 
        bot_qean.edit_message_text(chat_id=chat_id, message_id=call.message.message_id, text=f"*اختر سورة من احد السور الاتيه :*", reply_markup=keyboard,parse_mode='Markdown')   
    elif call.data == "altle1":
        keyboard = InlineKeyboardMarkup()
        buttons = []
        for i in range(100, 116):
            
            name_sor = sheet1.cell(row=i, column=2).value
            if name_sor:
                name_sor = str(name_sor)
                
            name_btan = str(f'mp{i}')
            # إنشاء زر جديد لكل سورة
            button = InlineKeyboardButton(text=f"*{name_sor}*", callback_data=name_btan,parse_mode='Markdown')
            buttons.append(button) # إضافة الزر إلى القائمة
            buttonk.append(name_btan)

            # إذا تم تجميع 4 أزرار، يتم إضافتها إلى الكيبورد
            if len(buttons) == 4:
                keyboard.row(*buttons)
                buttons = []  # إعادة تعيين القائمة لتجميع مجموعة جديدة من الأزرار

        # إضافة أي أزرار متبقية أقل من 4 بعد انتهاء الدورة
        button1 = InlineKeyboardButton(text="*الرجوع*", callback_data=f'alrle1',parse_mode='Markdown')
        keyboard.add(button1) 
        bot_qean.edit_message_text(chat_id=chat_id, message_id=call.message.message_id, text=f"*اختر سورة من احد السور الاتيه :*", reply_markup=keyboard,parse_mode='Markdown')   
    elif call.data == "altle2":

        mhlmat = mhlomat(int(bitn.get(bat1[0])), lengosh1[0])
        keyboard = InlineKeyboardMarkup()
        buttons = []
        for i in range(100, 158):
            name_sor = name_the_man[i]
            name_btan = str(f'nam_man{i}')
            man_the.append(name_btan)
            # إنشاء زر جديد لكل سورة
            button = InlineKeyboardButton(text=f"*{name_sor}*", callback_data=name_btan,parse_mode='Markdown')
            buttons.append(button) # إضافة الزر إلى القائمة
            buttonk.append(name_btan)

            # إذا تم تجميع 4 أزرار، يتم إضافتها إلى الكيبورد
            if len(buttons) == 3:
                keyboard.row(*buttons)
                buttons = []  # إعادة تعيين القائمة لتجميع مجموعة جديدة من الأزرار

        # إضافة أي أزرار متبقية أقل من 4 بعد انتهاء الدورة
        button1 = InlineKeyboardButton(text="*الرجوع*", callback_data=f'alrle2',parse_mode='Markdown')
        keyboard.add(button1) 
        bot_qean.edit_message_text(chat_id=chat_id, message_id=call.message.message_id, text=f"*{mhlmat}*", reply_markup=keyboard,parse_mode='Markdown')  

    elif call.data == "alrle":
        keyboard = InlineKeyboardMarkup()
        buttons = []  # قائمة مؤقتة لتجميع الأزرار

        for i in range(2, 100):
            name_sor = sheet1.cell(row=i, column=2).value
              # تحويل الاسم إلى نص
            if name_sor:
                name_sor = str(name_sor)

            # إنشاء زر جديد لكل سورة
            button = InlineKeyboardButton(text=f"*{name_sor}*", callback_data=f'sor{i}',parse_mode='Markdown')
            buttons.append(button)  # إضافة الزر إلى القائمة

            # إذا تم تجميع 4 أزرار، يتم إضافتها إلى الكيبورد
            if len(buttons) == 4:
                keyboard.row(*buttons)
                buttons = []  # إعادة تعيين القائمة لتجميع مجموعة جديدة من الأزرار

        # إضافة أي أزرار متبقية أقل من 4 بعد انتهاء الدورة
        if buttons:
            keyboard.row(*buttons)

        # إرسال الرسالة مع الكيبورد
        button1 = InlineKeyboardButton(text="*التالي*", callback_data=f'altle',parse_mode='Markdown')
        keyboard.add(button1)
        bot_qean.edit_message_text(chat_id=chat_id, message_id=call.message.message_id, text=f"*اختر سورة من احد السور الاتيه :*", reply_markup=keyboard,parse_mode='Markdown')
    elif call.data == "alrle1":
        keyboard = InlineKeyboardMarkup()
        buttons = []  # قائمة مؤقتة لتجميع الأزرار

        for i in range(2, 100):
            name_sor = sheet1.cell(row=i, column=2).value
              # تحويل الاسم إلى نص
            if name_sor:
                name_sor = str(name_sor)

            # إنشاء زر جديد لكل سورة
            button = InlineKeyboardButton(text=f"*{name_sor}*", callback_data=f'mp{i}',parse_mode='Markdown')
            buttons.append(button)  # إضافة الزر إلى القائمة

            # إذا تم تجميع 4 أزرار، يتم إضافتها إلى الكيبورد
            if len(buttons) == 4:
                keyboard.row(*buttons)
                buttons = []  # إعادة تعيين القائمة لتجميع مجموعة جديدة من الأزرار

        # إضافة أي أزرار متبقية أقل من 4 بعد انتهاء الدورة
        if buttons:
            keyboard.row(*buttons)

        # إرسال الرسالة مع الكيبورد
        button1 = InlineKeyboardButton(text="*التالي*", callback_data=f'altle1',parse_mode='Markdown')
        keyboard.add(button1)
        bot_qean.edit_message_text(chat_id=chat_id, message_id=call.message.message_id, text=f"*اختر سورة من احد السور الاتيه :*", reply_markup=keyboard,parse_mode='Markdown')
    elif call.data == "alrle1":
        keyboard = InlineKeyboardMarkup()
        buttons = []  # قائمة مؤقتة لتجميع الأزرار

        for i in range(100):
            mhlmat = mhlomat(int(bitn.get(bat1[0])), lengosh1[0])
            name_sor = name_the_man[i]
            name_btan = str(f'nam_man{i}')

            # إنشاء زر جديد لكل سورة
            button = InlineKeyboardButton(text=f"*{name_sor}*", callback_data=name_btan,parse_mode='Markdown')
            buttons.append(button)  # إضافة الزر إلى القائمة

            # إذا تم تجميع 4 أزرار، يتم إضافتها إلى الكيبورد
            if len(buttons) == 3:
                keyboard.row(*buttons)
                buttons = []  # إعادة تعيين القائمة لتجميع مجموعة جديدة من الأزرار

        # إضافة أي أزرار متبقية أقل من 4 بعد انتهاء الدورة
        if buttons:
            keyboard.row(*buttons)

        # إرسال الرسالة مع الكيبورد
        button1 = InlineKeyboardButton(text="*التالي*", callback_data=f'altle2',parse_mode='Markdown')
        keyboard.add(button1)
        bot_qean.edit_message_text(chat_id=chat_id, message_id=call.message.message_id, text=f"*{mhlmat}*", reply_markup=keyboard,parse_mode='Markdown')
    elif call.data == "tsfer":
        coun = 0
        keyboard = InlineKeyboardMarkup()
        btn_count = InlineKeyboardButton(text=str(coun), callback_data='tsbehz')
        btn_reset = InlineKeyboardButton(text="تصفير العداد", callback_data='tsfer')
        btn_back = InlineKeyboardButton(text="رجوع", callback_data='rgoa')
        keyboard.add(btn_count)
        keyboard.add(btn_reset)
        keyboard.add(btn_back)
        bot_qean.edit_message_text(chat_id=chat_id, message_id=call.message.message_id, text=f"تم تصفير العداد", reply_markup=keyboard)
    elif call.data == "rgoa":
        keyboard = InlineKeyboardMarkup()
        btn1 = InlineKeyboardButton(text="انواع التسبيح", callback_data='tsbehex')
        btn2 = InlineKeyboardButton(text="بداء التسبيح", callback_data='tsbehz')
        keyboard.add(btn1, btn2)
        bot_qean.edit_message_text(chat_id=chat_id, message_id=call.message.message_id, text="*اختر احد من الاخيرات الاتيه*\nملاحظة: التسبيح الإلكتروني لا يغني عن التسبيح باليد.",parse_mode='Markdown', reply_markup=keyboard)   
    elif call.data == "tsbehz":
        coun += 1
        keyboard = InlineKeyboardMarkup()
        btn_count = InlineKeyboardButton(text=str(coun), callback_data='tsbehz')
        btn_reset = InlineKeyboardButton(text="تصفير العداد", callback_data='tsfer')
        btn_back = InlineKeyboardButton(text="رجوع", callback_data='rgoa')
        keyboard.add(btn_count)
        keyboard.add(btn_reset)
        keyboard.add(btn_back)
        for x in selected_tsbeh:
            cox+=1
            if cox == 1:
                name = x 
            else:
                name = name +"\n"+x   
        if len(selected_tsbeh) >= 1:
            bot_qean.edit_message_text(chat_id=chat_id, message_id=call.message.message_id, text=f"*التسبيحات الي اخترتهم \n{name}\n عدد التسبيحات: {coun}*",parse_mode='Markdown', reply_markup=keyboard)
        else:
            bot_qean.edit_message_text(chat_id=chat_id, message_id=call.message.message_id, text=f"* عدد التسبيحات: {coun}*",parse_mode='Markdown', reply_markup=keyboard)    
@bot_qean.callback_query_handler(func=lambda call: call.data.startswith('tsbeh') or call.data in man_the)
def handle_tasbeeh_selection(call):
    chat_id = call.message.chat.id
    tsbeh_key = int(call.data.replace('tsbeh', ''))
    selected = tsbehe[tsbeh_key]

    if selected in selected_tsbeh:
        bot_qean.answer_callback_query(call.id, "لقد اخترت هذه التسبيحة مسبقًا!")
    else:
        selected_tsbeh.append(selected)
        bot_qean.answer_callback_query(call.id, f"تم اختيار التسبيحة: {selected}")

        # إعادة تحديث قائمة التسبيحات
        keyboard = generate_tsbeh_markup()
        bot_qean.edit_message_text(chat_id=chat_id, message_id=call.message.message_id,
                                   text=f"التسبيحات المختارة: {', '.join(selected_tsbeh)}\nاختر تسبيحة أخرى:", 
                                   reply_markup=keyboard)
    for betn in man_the:
        if call.data == betn:
            print(betn)
            bot_qean.send_audio(chat_id,f"{link_the_mp3[int(man_mp3.get(betn))]}")  
bot_qean.polling()