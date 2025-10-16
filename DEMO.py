import asyncio
import logging
from typing import Dict, List

from aiogram import Bot, Dispatcher, types, F
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.filters import Command

# Bot konfiguratsiyasi
BOT_TOKEN = "8305174817:AAFSt5pRyAMIl2EyExZ4p62sd9B8T76cyJc"

# Loggerni sozlash
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Bot va dispatcher ni yaratish
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


# Klaviaturalarni yaratish
def get_main_keyboard() -> ReplyKeyboardMarkup:
    """Asosiy menyu klaviaturasini yaratish"""
    buttons = [
        [KeyboardButton(text="📚 Kurslar"), KeyboardButton(text="🆕 Yangiliklar")],
        [KeyboardButton(text="🎥 YouTube"), KeyboardButton(text="📞 Aloqa")],
        [KeyboardButton(text="💬 Yordam"), KeyboardButton(text="ℹ️ Biz haqimizda")],
        [KeyboardButton(text="⭐ Imkoniyatlar"), KeyboardButton(text="👨‍🏫 Mentorlar")]
    ]
    keyboard = ReplyKeyboardMarkup(keyboard=buttons, resize_keyboard=True)
    return keyboard


def get_courses_inline_keyboard() -> InlineKeyboardMarkup:
    """Kurslar uchun inline klaviaturani yaratish"""
    buttons = [
        [InlineKeyboardButton(text="🐍 Python Asoslari", callback_data="course_python")],
        [InlineKeyboardButton(text="🤖 Sun'iy Intellekt", callback_data="course_ai")],
        [InlineKeyboardButton(text="🧠 Dasturlash Logikasi", callback_data="course_logic")],
        [InlineKeyboardButton(text="🌐 Web Dasturlash", callback_data="course_web")],
        [InlineKeyboardButton(text="📱 Mobile Dasturlash", callback_data="course_mobile")]
    ]
    keyboard = InlineKeyboardMarkup(inline_keyboard=buttons)
    return keyboard


def get_social_inline_keyboard() -> InlineKeyboardMarkup:
    """Ijtimoiy tarmoqlar uchun inline klaviaturani yaratish"""
    buttons = [
        [InlineKeyboardButton(text="📹 YouTube Kanal", url="https://www.youtube.com/@UstozAI")],
        [InlineKeyboardButton(text="📸 Instagram", url="https://instagram.com/ustozai")],
        [InlineKeyboardButton(text="📘 Facebook", url="https://facebook.com/ustozai")],
        [InlineKeyboardButton(text="💻 Veb-sayt", url="https://ustozai.uz")],
        [InlineKeyboardButton(text="📞 Telegram Kanal", url="https://t.me/ustozai")]
    ]
    keyboard = InlineKeyboardMarkup(inline_keyboard=buttons)
    return keyboard


def get_contact_inline_keyboard() -> InlineKeyboardMarkup:
    """Aloqa uchun inline klaviaturani yaratish"""
    buttons = [
        [InlineKeyboardButton(text="📞 Telefon", callback_data="contact_phone")],
        [InlineKeyboardButton(text="📧 Email", callback_data="contact_email")],
        [InlineKeyboardButton(text="📍 Manzil", callback_data="contact_address")],
        [InlineKeyboardButton(text="🌐 Veb-sayt", url="https://ustozai.uz")]
    ]
    keyboard = InlineKeyboardMarkup(inline_keyboard=buttons)
    return keyboard


# Kurslar ma'lumotlari
COURSES_DATA: Dict[str, Dict[str, str]] = {
    "course_python": {
        "title": "🐍 Python Asoslari",
        "description": "Python dasturlash tilini noldan o'rganish kursi.\n\n"
                      "📚 Kurs mazmuni:\n"
                      "• Dasturlash asoslari\n"
                      "• Python sintaksisi\n"
                      "• Funksiyalar va modullar\n"
                      "• Ma'lumotlar tuzilmasi\n"
                      "• Loyiha amaliyoti\n\n"
                      "⏰ Davomiylik: 3 oy\n"
                      "🎓 Daraja: Boshlang'ich\n"
                      "💵 Narxi: 499,000 so'm"
    },
    "course_ai": {
        "title": "🤖 Sun'iy Intellekt",
        "description": "Sun'iy intellekt va machine learning asoslari.\n\n"
                      "📚 Kurs mazmuni:\n"
                      "• AI asoslari\n"
                      "• Machine Learning\n"
                      "• Neural tarmoqlar\n"
                      "• Ma'lumotlar tahlili\n"
                      "• Real loyihalar\n\n"
                      "⏰ Davomiylik: 6 oy\n"
                      "🎓 Daraja: O'rta\n"
                      "💵 Narxi: 799,000 so'm"
    },
    "course_logic": {
        "title": "🧠 Dasturlash Logikasi",
        "description": "Dasturlashda mantiqiy fikrlashni rivojlantirish.\n\n"
                      "📚 Kurs mazmuni:\n"
                      "• Algoritmlar asoslari\n"
                      "• Masalalarni yechish\n"
                      "• Ma'lumotlar tuzilmalari\n"
                      "• Murakkablik tahlili\n"
                      "• Intervyu tayyorgarligi\n\n"
                      "⏰ Davomiylik: 2 oy\n"
                      "🎓 Daraja: Boshlang'ich\n"
                      "💵 Narxi: 299,000 so'm"
    },
    "course_web": {
        "title": "🌐 Web Dasturlash",
        "description": "Zamonaviy web dasturlash kursi.\n\n"
                      "📚 Kurs mazmuni:\n"
                      "• HTML, CSS, JavaScript\n"
                      "• React yoki Vue.js\n"
                      "• Backend (Node.js/Python)\n"
                      "• Ma'lumotlar bazasi\n"
                      "• Real loyihalar\n\n"
                      "⏰ Davomiylik: 6 oy\n"
                      "🎓 Daraja: O'rta\n"
                      "💵 Narxi: 899,000 so'm"
    },
    "course_mobile": {
        "title": "📱 Mobile Dasturlash",
        "description": "Mobil ilovalar yaratish kursi.\n\n"
                      "📚 Kurs mazmuni:\n"
                      "• Flutter yoki React Native\n"
                      "• iOS/Android dasturlash\n"
                      "• UI/UX dizayn\n"
                      "• API integratsiyasi\n"
                      "• App Store/Play Market\n\n"
                      "⏰ Davomiylik: 5 oy\n"
                      "🎓 Daraja: O'rta\n"
                      "💵 Narxi: 799,000 so'm"
    }
}

# Yangiliklar ma'lumotlari
NEWS_DATA: List[str] = [
    "🎉 **Yangi kurs: Sun'iy Intellekt amaliyoti**\n"
    "Yangi amaliy kursimiz ishga tushdi! Real loyihalar orqali AI ni o'rganing.\n"
    "📅 Start: 15-yanvar\n"
    "🔥 Chegirma: 20% (faqat birinchi 50 talaba)",

    "🏆 **Dasturlash Olimpiadasi**\n"
    "Yil oxiriga xos dasturlash musobaqasi boshlandi.\n"
    "🎁 Sovg'alar: Noutbuk, telefon va sertifikatlar\n"
    "⏳ Muddati: 31-dekabrgacha",

    "📚 **Qishki intensiv kurslar**\n"
    "Qishgi ta'tilda tezkor o'rganish imkoniyati.\n"
    "✨ Kurslar: Python, Web, Mobile, AI\n"
    "💫 Aralash format: Online + Offline"
]


# Start komandasi
@dp.message(Command("start"))
async def send_welcome(message: types.Message):
    """Foydalanuvchini botga start bosganda qabul qilish"""
    welcome_text = (
        "🤖 **UstozAI Demo Bot-ga xush kelibsiz!**\n\n"
        "Bizning platforma orqali zamonaviy kasblarni o'rganing va "
        "kelajagingizni yarating! 💫\n\n"
        "Quyidagi menyudan kerakli bo'limni tanlang:"
    )
    
    await message.answer(welcome_text, reply_markup=get_main_keyboard(), parse_mode="Markdown")


# Asosiy menyu bo'limlari
@dp.message(F.text == "📚 Kurslar")
async def show_courses(message: types.Message):
    """Kurslar ro'yxatini ko'rsatish"""
    courses_text = (
        "🎯 **Bizning Kurslarimiz**\n\n"
        "Har bir kurs amaliy loyihalar va real tajriba asosida tuzilgan. "
        "Quyidagi kurslardan birini tanlang va batafsil ma'lumot oling:"
    )
    
    await message.answer(courses_text, parse_mode="Markdown")
    await message.answer("📖 Kurslar ro'yxati:", reply_markup=get_courses_inline_keyboard())


@dp.message(F.text == "🆕 Yangiliklar")
async def show_news(message: types.Message):
    """Yangiliklarni ko'rsatish"""
    news_text = "📢 **So'nggi Yangiliklar va E'lonlar**\n\n"
    
    for i, news_item in enumerate(NEWS_DATA, 1):
        news_text += f"{i}. {news_item}\n\n{'─' * 40}\n\n"
    
    news_text += "💡 **Batafsil ma'lumot uchun biz bilan bog'laning!**"
    
    await message.answer(news_text, parse_mode="Markdown")


@dp.message(F.text == "🎥 YouTube")
async def show_youtube(message: types.Message):
    """YouTube kanal haqida ma'lumot"""
    youtube_text = (
        "🎬 **UstozAI YouTube Kanal**\n\n"
        "Bizning YouTube kanalimizda bepul darslar, "
        "amaliy loyihalar va foydali maslahatlar mavjud!\n\n"
        "📹 **Kanal mazmuni:**\n"
        "• Bepul dasturlash darslari\n"
        "• Amaliy loyiha qurish\n"
        "• Intervyu tayyorgarligi\n"
        "• Texnologiya yangiliklari\n"
        "• Master-klasslar\n\n"
        "✅ **Obuna bo'ling va yangi videolardan xabardor bo'ling!**"
    )
    
    await message.answer(youtube_text, parse_mode="Markdown")
    await message.answer("📎 Havolalar:", reply_markup=get_social_inline_keyboard())


@dp.message(F.text == "📞 Aloqa")
async def show_contact(message: types.Message):
    """Aloqa ma'lumotlari"""
    contact_text = (
        "📞 **Biz bilan bog'laning**\n\n"
        "Har qanday savol yoki taklifingiz bo'lsa, quyidagi "
        "aloqa usullari orqali bizga murojaat qiling:\n\n"
        "⏰ **Ish vaqti:** 9:00 - 18:00\n"
        "📅 **Ish kunlari:** Dushanba - Shanba"
    )
    
    await message.answer(contact_text, parse_mode="Markdown")
    await message.answer("Aloqa ma'lumotlari:", reply_markup=get_contact_inline_keyboard())


@dp.message(F.text == "💬 Yordam")
async def show_help(message: types.Message):
    """Yordam bo'limini ko'rsatish"""
    help_text = (
        "💬 **Yordam Markazi**\n\n"
        "Savolingiz bo'lsa, uni shu yerga yozib qoldiring. "
        "Mutaxassislarimiz sizga 24 soat ichida javob berishadi.\n\n"
        "❓ **Ko'p so'raladigan savollar:**\n"
        "• Kurs qanday boshlanadi?\n"
        "• To'lov usullari qanday?\n"
        "• Sertifikat berilasizmi?\n"
        "• Ishga joylashishda yordam?\n\n"
        "📝 Savolingizni yozing, tez orada javob beramiz!"
    )
    
    await message.answer(help_text, parse_mode="Markdown")


@dp.message(F.text == "ℹ️ Biz haqimizda")
async def show_about(message: types.Message):
    """UstozAI haqida ma'lumot"""
    about_text = (
        "ℹ️ **UstozAI haqida**\n\n"
        "**UstozAI** - bu zamonaviy onlayn ta'lim platformasi bo'lib, "
        "sun'iy intellekt va dasturlash bo'yicha sifatli bilimlar beradi.\n\n"
        "🎯 **Maqsadimiz:**\n"
        "• Har bir insonga dasturlashni o'rgatish\n"
        "• Sun'iy intellekt texnologiyalarini targ'ib qilish\n"
        "• Amaliy ko'nikmalarni rivojlantirish\n"
        "• Yosh mutaxassislarni tayyorlash\n\n"
        "📊 **Bizning natijalar:**\n"
        "• 700,000+ o'quvchi\n"
        "• 50+ professional kurs\n"
        "• 95% muvaffaqiyat darajasi\n"
        "• 1000+ ishga joylashgan\n\n"
        "💫 **Kelajagimiz:**\n"
        "• Xalqaro sertifikatlar\n"
        "• Korxona hamkorliklari\n"
        "• Startap inkubatori"
    )
    
    await message.answer(about_text, parse_mode="Markdown")


@dp.message(F.text == "⭐ Imkoniyatlar")
async def show_opportunities(message: types.Message):
    """Imkoniyatlar haqida ma'lumot"""
    opp_text = (
        "⭐ **Platforma Imkoniyatlari**\n\n"
        "📚 **Ta'lim:**\n"
        "• Interaktiv darslar\n"
        "• Video materiallar\n"
        "• Amaliy topshiriqlar\n"
        "• Real loyihalar\n\n"
        "👨‍🏫 **Qo'llab-quvvatlash:**\n"
        "• Shaxsiy mentor\n"
        "• Guruхlar jamoasi\n"
        "• 24/7 konsultatsiya\n"
        "• Code review\n\n"
        "🎓 **Karyera:**\n"
        "• Sertifikatlar\n"
        "• Ish topishda yordam\n"
        "• Portfolio yaratish\n"
        "• Intervyu tayyorgarligi\n\n"
        "💼 **Qo'shimcha:**\n"
        "• Startup loyihalar\n"
        "• Hamkorlik dasturlari\n"
        "• Tanlov va grantlar"
    )
    
    await message.answer(opp_text, parse_mode="Markdown")


@dp.message(F.text == "👨‍🏫 Mentorlar")
async def show_mentors(message: types.Message):
    """Mentorlar haqida ma'lumot"""
    mentors_text = (
        "👨‍🏫 **Bizning Mentorlar**\n\n"
        "🎯 **Professional jamoa:**\n"
        "• 5+ yillik tajriba\n"
        "• Real loyiha tajribasi\n"
        "• Sanoat mutaxassislari\n"
        "• Xalqaro sertifikatlar\n\n"
        "💡 **Mentorlik usuli:**\n"
        "• Shaxsiy yondashuv\n"
        "• Amaliy maslahatlar\n"
        "• Karyera yo'naltirish\n"
        "• Doimiy qo'llab-quvvatlash\n\n"
        "⭐ **Mentorlarimiz:**\n"
        "• Senior dasturchilar\n"
        "• AI mutaxassislari\n"
        "• Tizim arxitektorlari\n"
        "• Startup asoschilari\n\n"
        "📞 **Mentor bilan bog'lanish uchun 'Aloqa' bo'limiga murojaat qiling!**"
    )
    
    await message.answer(mentors_text, parse_mode="Markdown")


# Inline tugmalar uchun callback handler
@dp.callback_query(F.data.startswith('course_'))
async def process_course_callback(callback_query: types.CallbackQuery):
    """Kurslar bo'yicha callback larni qayta ishlash"""
    course_key = callback_query.data
    
    if course_key in COURSES_DATA:
        course = COURSES_DATA[course_key]
        response_text = f"**{course['title']}**\n\n{course['description']}"
        
        await callback_query.answer()
        await callback_query.message.answer(
            response_text,
            parse_mode="Markdown"
        )
    else:
        await callback_query.answer("Kurs topilmadi!")


@dp.callback_query(F.data.startswith('contact_'))
async def process_contact_callback(callback_query: types.CallbackQuery):
    """Aloqa callback larni qayta ishlash"""
    contact_type = callback_query.data
    
    if contact_type == "contact_phone":
        text = "📞 **Telefon raqamlarimiz:**\n+998 90 123 45 67\n+998 91 234 56 78"
        await callback_query.answer()
        await callback_query.message.answer(text, parse_mode="Markdown")
    
    elif contact_type == "contact_email":
        text = "📧 **Email manzillarimiz:**\ninfo@ustozai.uz\nsupport@ustozai.uz"
        await callback_query.answer()
        await callback_query.message.answer(text, parse_mode="Markdown")
    
    elif contact_type == "contact_address":
        text = "📍 **Bizning manzil:**\nToshkent shahar, Yunusobod tumani, Navoiy ko'chasi, 123-uy"
        await callback_query.answer()
        await callback_query.message.answer(text, parse_mode="Markdown")


# Noma'lum xabarlarga javob
@dp.message()
async def handle_unknown_messages(message: types.Message):
    """Noma'lum xabarlarga javob berish"""
    await message.answer(
        "❌ Noma'lum buyruq. Iltimos, quyidagi menyudan kerakli bo'limni tanlang:",
        reply_markup=get_main_keyboard()
    )


# Asosiy funksiya
async def main():
    """Asosiy dastur funksiyasi"""
    logger.info("Bot ishga tushmoqda...")
    
    try:
        # Botni ishga tushirish
        await dp.start_polling(bot)
    except Exception as e:
        logger.error(f"Xatolik yuz berdi: {e}")
    finally:
        # Botni to'xtatish
        await bot.session.close()


# Dasturni ishga tushirish
if __name__ == "__main__":
    asyncio.run(main())
