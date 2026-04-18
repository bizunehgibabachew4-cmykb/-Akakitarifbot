import telebot
from telebot import types

# 1. ቦቱን ማገናኘት
TOKEN = '8700881609:AAFsuVttXyqHCIqz_JmQhlijHeq3HCHPcpc'
bot = telebot.TeleBot(TOKEN)

# 2. የደህንነት መለያዎች
ADMIN_ID = "8508303292"
OFFICIAL_PASSWORD = "162123"

# 3. የታሪፍ መረጃዎች
tariffs = [
    {"origin": "ገላን ኮንዶሚኒየም", "destination": "ሳሪስ አቦ", "fare": "35 ብር"},
    {"origin": "ቃሊቲ ቶታል", "destination": "ሜክሲኮ", "fare": "45 ብር"},
 {"origin" :"ሳሪስአቦ" ,"destination" :"ማሪያምማዞሪያ" ,"fare":"20ብር"},
{"origin":"ሳሪስአቦ","destination":"ተክለሀይማኖት","fare":"40ብር"},
{"origin":"ሳሪስአቦ","destination":"ቦሌድልድይ","fare":"25ብር"},
{"origin":"ማሰልጠኛ","destination":"ጀሞ","fare":"25ብር"},
{"origin":"ገላንኮንደምንየም","destination":"መገናኛ","fare":"55ብር"},
{"origin":"ገላንኮንደምንየም","destination":"ሜክሲኮ","fare":"50ብር"},
{"origin":"ገላንኮንደምንየም","destination":"ለገሀር","fare":"50ብር"},
{"origin":"የሺቶታል","destination":"ሳሪስሽዋዳቦ","fare":"35ብር"},
{"origin":"የሺቶታል","destination":"አየርጤና","fare":"60ብር"},
{"origin":"የሺቶታል","destination":"አውቶቢስተራ","fare":"60ብር"},
{"origin":"የሺቶታል","destination":"እስቴደም","fare":"55ብር"},
{"origin":"ጡርነሽቤጂንግ","destination":"ጎሮ","fare":"50ብር"},
{"origin":"ገላንኮደምንየም","destination":"አየርጤና","fare":"50ብር"},
{"origin":"ውሀልማት","destination":"መገናኛ","fare":"40ብር"},
{"origin":"ውሃልማት","destination":"አደይአበባ","fare":"20ብር"},
{"origin":"አድይአበባ","destination":"ፒያሳ","fare":"35ብር"},
{"origin":"አድይአበባ","destination":"ብሄራዊጫፍ","fare":"25ብር"},
{"origin":"አድይአበባ","destination":"በቀበሌ","fare":"10ብር"},
{"origin":"አድይአበባድልድይ","destination":"መገናኛ","fare":"25ብር"},
{"origin":"አድይአበባ","destination":"ሜክሲኮ","fare":"25ብር"},   
{"origin":"አድይአበባ","destination":"ፒያሳ","fare":"35ብር"},
{"origin":"ሳሪስሽዋዳቦ","destination":"አውቶቢስተራ","fare":"40ብር"},
{"origin":"ሳሪስሽዋዳቦ","destination":"ጎጃምበረንዳ","fare":"40ብር"},
{"origin":"ሳሪስሽዋዳቦ","destination":"ሜክሲኮ","fare":"25ብር"},
{"origin":"ሳሪስሽዋዳቦ","destination":"እስቴደም","fare":"25ብር"},
{"origin":"ሳሪስአቦ","destination":"መገናኛ","fare":"40ብር"},
{"origin":"ሳሪስአቦ","destination":"እስቴደም","fare":"35ብር"},
{"origin":"ሳሪስአቦማዞሪያ","destination":"ኮንደምንየም","fare":"20ብር"},
{"origin":"ሳሪስአቦ","destination":"ፒያሳ","fare":"40ብር"},
{"origin":"ቃሊቲ","destination":"ለገሀር","fare":"45ብር"},
{"origin":"ቃሊቲ","destination":"መርካቶ","fare":"55ብር"},
{"origin":"ቃሊቲ","destination":"ቦሌድልድይ","fare":"40ብር"},
{"origin":"ቃሊቲ","destination":"ፒያሳ","fare":"40ብር"},
{"origin":"ቃሊቲ","destination":"ታችሰፈር","fare":"255ብር"},
{"origin":"ቃሊቲ","destination":"ገላንኦሮሚያ","fare":"40ብር"},
{"origin":"ቃሊቲ","destination":"ኢላላፈርዳ","fare":"25ብር"},
{"origin":"አቃቂገበያ","destination":"ሳሪስሽዋዳቦ","fare":"40ብር"},
{"origin":"አቃቂገበያ","destination":"ገላንኮንደምንየም","fare":"20ብር"},
{"origin":"ከአቃቂመነሃሪያ","destination":"ገላንከተማ","fare":"25ብር"},
{"origin":"አቃቂገበያ","destination":"ገላንኦሮሚያ","fare":"25ብር"},
{"origin":"አቃቂቆርቆሮ","destination":"ሳሪስአቦ","fare":"40ብር"},
{"origin":"አቃቂገበያ","destination":"ሳሪስሽዋዳቦ","fare":"40ብር"},
{"origin":"አቃቂንግድባንክ","destination":"ሳሪስአቦ","fare":"35ብር"},
{"origin":"አቃቂንግድባንክ","destination":"ኬላ","fare":"20ብር"},
{"origin":"አቃቂገበያ","destination":"ኢላላፈርዳ","fare":"25ብር"},
{"origin":"አቃቂገበያ","destination":"መርካቶ","fare":"60ብር"},
{"origin":"መሿለኪያ","destination":"ሳሪስሽዋዳቦ","fare":"35ብር"},
{"origin":"መሿለኪያ","destination":"ኮዬፈጨ","fare":"25ብር"},    
{"origin":"መሿለኪያ","destination":"ታችሰፈር","fare":"25ብር"},  
{"origin":"ቱልድምቱ","destination":"ንፋስስልክ","fare":"20ብር"},
{"origin":"ሳሪስሸዋ","destination":"እስቴደም","fare":"25ብር"}, 
{"origin":"ቱልድምቱ","destination":"ንፋስስልክ","fare":"20ብር"},
{"origin":"ሳሪስአቦ","destination":"ተክለሀይማኖት","fare":"40ብር"},
{"origin":"ቃሊቲቶታል","destination":"አውቶቢስተራ","fare":"55ብር"},
{"origin":"ማሰልጠኛ","destination":"ጀሞ","fare":"25ብር"},
{"origin":"ቃሊቲ","destination":"አየርጤና","fare":"55ብር"},
{"origin":"ቃሊቲ","destination":"እስቴደም","fare":"40ብር"},
{"origin":"ቃሊቲ","destination":"ጎጃምበረንዳ","fare":"55ብር"},
{"origin":"ቃሊቲ","destination":"ሳሪስሽዋዳቦ","fare":"25ብር"},
{"origin":"ገላንኮንደምንየም","destination":"ሳሪስሽዋደሰቦ","fare":"35ብር"},
{"origin":"ቃሊቲ","destination":"መገናኛ","fare":"50ብር"},
]





# 4. ዋናው ሜኑ
@bot.message_handler(commands=['start'])
def send_welcome(message):
    markup = types.ReplyKeyboardMarkup(row_width=2, resize_keyboard=True)
    btn1 = types.KeyboardButton("🔍 ታሪፍ ለመፈለግ")
    btn2 = types.KeyboardButton("📋 ሙሉ የታሪፍ ዝርዝር")
    btn3 = types.KeyboardButton("📩 የሰራተኞች ሪፖርት/SOS")
    btn4 = types.KeyboardButton("❓ እርዳታ ለማግኘት")
    markup.add(btn1, btn2, btn3, btn4)
    bot.send_message(message.chat.id, "እንኳን ወደ አቃቂ ቃሊቲ ትራንስፖርት ቢሮ ረዳት ቦት በሰላም መጡ!", reply_markup=markup)

# 5. የሰራተኞች ክፍል ማረጋገጫ (ይህ ከታሪፍ ፍለጋው መቅደም አለበት)
def check_staff_access(message):
    if message.text.strip() == OFFICIAL_PASSWORD:
        markup = types.ReplyKeyboardMarkup(row_width=1, resize_keyboard=True)
        markup.add(types.KeyboardButton("🚨 አስቸኳይ SOS"), types.KeyboardButton("🏠 ወደ ዋና ሜኑ"))
        bot.send_message(message.chat.id, "✅ ተፈቅዶልዎታል! ጥሪ ለማስተላለፍ '🚨 አስቸኳይ SOS' ይጫኑ።", reply_markup=markup)
    else:
        bot.send_message(message.chat.id, "❌ የተሳሳተ ሚስጥራዊ ቁጥር! መድረስ አይችሉም።")

# 6. የ SOS መልእክት መላኪያ
@bot.message_handler(func=lambda message: message.text == "🚨 አስቸኳይ SOS")
def send_sos(message):
    bot.send_message(ADMIN_ID, f"⚠️ አስቸኳይ የSOS ጥሪ!\n\nባለሙያ፦ {message.from_user.first_name}\nID፦ {message.chat.id}")
    bot.send_message(message.chat.id, "✅ የSOS ጥሪዎ ለኃላፊዎች ተላልፏል።")

# 7. አጠቃላይ መልእክቶች
@bot.message_handler(func=lambda message: True)
def handle_messages(message):
    if message.text == "🔍 ታሪፍ ለመፈለግ":
        bot.send_message(message.chat.id, "እባክዎ መነሻ ወይም መድረሻ ቦታ ይጻፉ (ለምሳሌ፦ ቃሊቲ)")
    
    elif message.text == "📋 ሙሉ የታሪፍ ዝርዝር":
        all_text = "📋 ሙሉ የታሪፍ ዝርዝር፦\n\n"
        for route in tariffs:
            all_text += f"🚩 {route['origin']} ➡️ {route['destination']}\n💰 ዋጋ፦ {route['fare']}\n"
            all_text += "------------------------\n"
        bot.send_message(message.chat.id, all_text)

    elif message.text == "📩 የሰራተኞች ሪፖርት/SOS":
        msg = bot.send_message(message.chat.id, "ይህ ክፍል ለሰራተኞች ብቻ ነው። እባክዎ ሚስጥራዊ ቁጥሩን ያስገቡ፦", reply_markup=types.ForceReply())
        bot.register_next_step_handler(msg, check_staff_access)

    elif message.text == "❓ እርዳታ ለማግኘት":
        help_text = "📖 መመሪያ፦\n1. ታሪፍ ለመፈለግ የቦታ ስም ይጻፉ።\n2. ለሰራተኞች በሚስጥር ቁጥር ይግቡ።"
        bot.send_message(message.chat.id, help_text)
        
    elif message.text == "🏠 ወደ ዋና ሜኑ":
        send_welcome(message)

    else:
        # የታሪፍ ፍለጋ
        query = message.text
        results = ""
        for route in tariffs:
            if query in route["origin"] or query in route["destination"]:
                results += f"🚩 {route['origin']} ➡️ {route['destination']}\n💰 ዋጋ፦ {route['fare']}\n"
                results += "------------------------\n"
        
        if results:
            bot.send_message(message.chat.id, results)
        else:
            bot.send_message(message.chat.id, "ይቅርታ፣ የመዘገቡት ቦታ በታሪፍ ዝርዝራችን ውስጥ አልተገኘም።")

print("ቦቱ ስራ ጀምሯል...")
bot.polling(none_stop=True)