import logging
from telegram import Update, ReplyKeyboardMarkup, ReplyKeyboardRemove
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ConversationHandler,
    ContextTypes,
    filters,
)

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO
)
logger = logging.getLogger(__name__)

# ==========================================
# የእርስዎ Token እና Telegram ID ገብተዋል
# ==========================================
BOT_TOKEN = "8792632682:AAEgBtMpXPUzDBTpS_FCuxMZh7Iujw7kdAM"
ADMIN_CHAT_ID = 8946406012  #[span_1](start_span)[span_1](end_span)

# የውይይት ደረጃዎች (States)
(
    FULL_NAME,
    PHONE,
    GENDER,
    AGE,
    EDUCATION,
    EXPERIENCE,
    LANGUAGES,
    REGION,
    ZONE_SUBCITY,
    CURRENT_ADDRESS,
    AREA_OF_WORK,
    ID_FRONT,
    ID_BACK,
    PAYMENT_RECEIPT,
) = range(14)

# ምርጫዎች
GENDER_OPTIONS = [["ወንድ / Male", "ሴት / Female"]]

EDUCATION_OPTIONS = [
    ["8ኛ ክፍል ያጠናቀቀ", "10ኛ/12ኛ ክፍል ያጠናቀቀ"],
    ["TVET / ዲፕሎማ", "የመጀመሪያ ዲግሪ"],
    ["ማስተርስ እና ከዚያ በላይ"],
]

EXPERIENCE_OPTIONS = [
    ["የስራ ልምድ የለኝም (0 Years)", "ከ1 ዓመት በታች"],
    ["1 - 3 ዓመት", "ከ3 ዓመት በላይ"],
]

REGION_OPTIONS = [
    ["አዲስ አበባ (Addis Ababa)", "ድሬዳዋ (Dire Dawa)"],
    ["ሐረሪ ክልል / ሐረር ከተማ (Harari / Harar)", "ኦሮሚያ ክልል (Oromia)"],
    ["አማራ ክልል (Amhara)", "ትግራይ ክልል (Tigray)"],
    ["ደቡብ ኢትዮጵያ ክልል (South Ethiopia)", "ማዕከላዊ ኢትዮጵያ ክልል (Central Ethiopia)"],
    ["ሲዳማ ክልል (Sidama)", "ሶማሌ ክልል (Somali)"],
    ["አፋር ክልል (Afar)", "ቤኒሻንጉል ጉሙዝ (Benishangul-Gumuz)"],
    ["ጋምቤላ ክልል (Gambella)", "ደቡብ ምዕራብ ኢትዮጵያ (South West)"],
]

WORK_AREAS = [
    ["1. የህፃናት ጥበቃ (Child Protection)", "2. ጤና (Health)"],
    ["3. ትምህርት (Education)", "4. አስተዳደር (Administration)"],
    ["5. ሎጂስቲክስ እና አቅርቦት (Logistics)", "6. ፋይናንስ እና ሂሳብ (Finance)"],
    ["7. አይቲ እና ቴክኖሎጂ (IT Support)", "8. የአደጋ ስጋት ቅነሳ (DRR)"],
    ["9. ውሃ፣ ጽዳት እና ንፅህና (WASH)", "10. የሰው ሀይል አስተዳደር (Human Resources)"],
    ["11. ኮሙኒኬሽን እና ህዝብ ግንኙነት", "12. የአመጋገብ ድጋፍ (Nutrition)"],
    ["13. ክትትል እና ግምገማ (M&E)", "14. ማህበራዊ አገልግሎት (Social Work)"],
    ["15. ግዥ እና ንብረት አስተዳደር", "16. ሹፌር እና ትራንስፖርት (Driver/Transport)"],
    ["17. መጋዘን ጥበቃ እና ቁጥጥር", "18. የጥበቃ እና ደህንነት (Security)"],
    ["19. ተላላኪ (Messenger)"],
]


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    """ምዝገባውን በትህትና የሚጀምር"""
    context.user_data.clear()
    user_first_name = update.message.from_user.first_name or "አመልካች"

    welcome_text = (
        f"ሰላም <b>{user_first_name}</b>፣ እንኳን ደህና መጡ!\n\n"
        "<b>UNICEF - የስራ እድል መመዝገቢያ</b>\n"
        "ዓለም አቀፍ የስራ እድል ምዝገባ።\n\n"
        "📌 <b>ማሳሰቢያ:</b> በዜሮ ዓመት (0 Years) ልምድ ማመልከት የሚቻል ሲሆን፣ "
        "ቋንቋ መቻል ግዴታ አይደለም፤ ወደ ሥራው ሲገቡ ሙሉ ስልጠና ይሰጣል።\n\n"
        "ምዝገባዎን በስርዓት እንጀምር። እባክዎ <b>ሙሉ ስምዎን</b> (እንደ መታወቂያው) በትክክል ያስገቡ፦"
    )

    await update.message.reply_text(
        welcome_text,
        parse_mode="HTML",
        reply_markup=ReplyKeyboardRemove(),
    )
    return FULL_NAME


async def get_full_name(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    full_name = update.message.text.strip()
    if len(full_name) < 3:
        await update.message.reply_text(
            "ይቅርታ፣ ያስገቡት ስም በጣም አጭር ነው። እባክዎ እንደ መታወቂያዎ ያለውን <b>ሙሉ ስምዎን</b> ያስገቡ፦",
            parse_mode="HTML",
        )
        return FULL_NAME

    context.user_data["full_name"] = full_name
    await update.message.reply_text(
        f"አመሰግናለሁ <b>{full_name}</b>።\n\n"
        "አሁን ደግሞ <b>ስልክ ቁጥርዎን</b> ያስገቡ (ለምሳሌ፡ 0911... ወይም 0711...)፦",
        parse_mode="HTML",
    )
    return PHONE


async def get_phone(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    phone = update.message.text.strip()
    if len(phone) < 9:
        await update.message.reply_text(
            "እባክዎ ትክክለኛ የስልክ ቁጥር ያስገቡ (ቢያንስ 9 አሃዞች ያሉት)፦"
        )
        return PHONE

    context.user_data["phone"] = phone
    keyboard = ReplyKeyboardMarkup(GENDER_OPTIONS, resize_keyboard=True, one_time_keyboard=True)
    await update.message.reply_text(
        "በጣም ጥሩ። እባክዎ <b>ጾታዎን</b> ከታች ካሉት አማራጮች ይምረጡ፦",
        parse_mode="HTML",
        reply_markup=keyboard,
    )
    return GENDER


async def get_gender(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    gender = update.message.text.strip()
    valid_genders = ["ወንድ / Male", "ሴት / Female"]
    if gender not in valid_genders:
        keyboard = ReplyKeyboardMarkup(GENDER_OPTIONS, resize_keyboard=True, one_time_keyboard=True)
        await update.message.reply_text(
            "እባክዎ ከታች ካሉት ቁልፎች አንዱን በመጫን <b>ጾታዎን</b> ይምረጡ፦",
            parse_mode="HTML",
            reply_markup=keyboard,
        )
        return GENDER

    context.user_data["gender"] = gender
    await update.message.reply_text(
        "እባክዎ <b>እድሜዎን</b> በቁጥር ያስገቡ (ለምሳሌ፡ 25)፦",
        parse_mode="HTML",
        reply_markup=ReplyKeyboardRemove(),
    )
    return AGE


async def get_age(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    age_text = update.message.text.strip()
    if not age_text.isdigit() or not (16 <= int(age_text) <= 75):
        await update.message.reply_text(
            "እባክዎ ትክክለኛ <b>እድሜዎን</b> በቁጥር ብቻ ያስገቡ (ከ16 እስከ 75 ዓመት)፦",
            parse_mode="HTML",
        )
        return AGE

    context.user_data["age"] = age_text
    keyboard = ReplyKeyboardMarkup(EDUCATION_OPTIONS, resize_keyboard=True, one_time_keyboard=True)
    await update.message.reply_text(
        "እባክዎ <b>የትምህርት ደረጃዎን</b> ከታች ካሉት አማራጮች ይምረጡ፦",
        parse_mode="HTML",
        reply_markup=keyboard,
    )
    return EDUCATION


async def get_education(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    education = update.message.text.strip()
    context.user_data["education"] = education

    keyboard = ReplyKeyboardMarkup(EXPERIENCE_OPTIONS, resize_keyboard=True, one_time_keyboard=True)
    await update.message.reply_text(
        "እባክዎ <b>የስራ ልምድዎን</b> ሁኔታ ይምረጡ (በዜሮ ዓመት ልምድ ማመልከት ይቻላል)፦",
        parse_mode="HTML",
        reply_markup=keyboard,
    )
    return EXPERIENCE


async def get_experience(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    experience = update.message.text.strip()
    context.user_data["experience"] = experience

    await update.message.reply_text(
        "ቋንቋ መቻል ግዴታ ባይሆንም፣ <b>የሚያውቁትን ቋንቋ (ቋንቋዎች)</b> ይጻፉ "
        "(ለምሳሌ፡ አማርኛ፣ ኦሮምኛ፣ እንግሊዝኛ ወይም የአካባቢ ቋንቋ፤ ካልቻሉ <b>ምንም</b> ብለው ይጻፉ)፦",
        parse_mode="HTML",
        reply_markup=ReplyKeyboardRemove(),
    )
    return LANGUAGES


async def get_languages(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    languages = update.message.text.strip()
    context.user_data["languages"] = languages

    keyboard = ReplyKeyboardMarkup(REGION_OPTIONS, resize_keyboard=True, one_time_keyboard=True)
    await update.message.reply_text(
        "እባክዎ <b>የሚሰሩበትን ክልል ወይም ከተማ</b> ይምረጡ፦",
        parse_mode="HTML",
        reply_markup=keyboard,
    )
    return REGION


async def get_region(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    region = update.message.text.strip()
    context.user_data["region"] = region

    await update.message.reply_text(
        f"የመረጡት ክልል/ከተማ፡ <b>{region}</b>\n\n"
        "አሁን ደግሞ <b>የሚሰሩበትን ዞን / ክፍለ ከተማ / ወረዳ</b> ይጻፉ፦",
        parse_mode="HTML",
        reply_markup=ReplyKeyboardRemove(),
    )
    return ZONE_SUBCITY


async def get_zone_subcity(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    zone = update.message.text.strip()
    context.user_data["zone_subcity"] = zone

    await update.message.reply_text(
        "እባክዎ <b>የአሁን መኖሪያ አድራሻዎን</b> (ከተማ/ቀበሌ/ልዩ ቦታ) በግልጽ ይጻፉ፦",
        parse_mode="HTML",
    )
    return CURRENT_ADDRESS


async def get_current_address(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    address = update.message.text.strip()
    context.user_data["current_address"] = address

    keyboard = ReplyKeyboardMarkup(WORK_AREAS, resize_keyboard=True, one_time_keyboard=True)
    await update.message.reply_text(
        "እባክዎ <b>የማመልከቻውን / የስራ ዘርፍ</b> ከ1 እስከ 19 ካሉት አማራጮች ይምረጡ፦",
        parse_mode="HTML",
        reply_markup=keyboard,
    )
    return AREA_OF_WORK


async def get_area_of_work(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    area = update.message.text.strip()
    context.user_data["area_of_work"] = area

    await update.message.reply_text(
        f"የመረጡት የስራ ዘርፍ፡ <b>{area}</b>\n\n"
        "ለማረጋገጫ እንዲረዳ እባክዎ <b>የመታወቂያ ፊት ፎቶ (ID Front Photo)</b> ይላኩ፦",
        parse_mode="HTML",
        reply_markup=ReplyKeyboardRemove(),
    )
    return ID_FRONT


async def get_id_front(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    if not update.message.photo:
        await update.message.reply_text(
            "እባክዎ የመታወቂያውን <b>ፊት ፎቶ (Photo)</b> ብቻ ይላኩ፦",
            parse_mode="HTML",
        )
        return ID_FRONT

    context.user_data["id_front"] = update.message.photo[-1].file_id
    await update.message.reply_text(
        "የመታወቂያ ፊት ፎቶ በአግባቡ ደርሷል። አሁን ደግሞ <b>የመታወቂያ ጀርባ ፎቶ (ID Back Photo)</b> ይላኩ፦",
        parse_mode="HTML",
    )
    return ID_BACK


async def get_id_back(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    if not update.message.photo:
        await update.message.reply_text(
            "እባክዎ የመታወቂያውን <b>ጀርባ ፎቶ (Photo)</b> ብቻ ይላኩ፦",
            parse_mode="HTML",
        )
        return ID_BACK

    context.user_data["id_back"] = update.message.photo[-1].file_id

    payment_warning = (
        "⚠️ <b>የክፍያ ማስታወቂያ እና ማስጠንቀቂያ</b>\n\n"
        "የምዝገባ ማረጋገጫ ለማግኘት የክፍያ ዋጋ <b>249 ብር</b> በቴሌብር ስልክ ቁጥር "
        "<b>0957200422</b> ክፍያውን ፈጽመው የክፍያ ደረሰኝ ስክሪንሾት ያስገቡ። "
        "የክፍያ ደረሰኝ ያላስገቡ አመልካቾች ወደ ቀጣይ የስራ ሂደት እና ስራ የመያዝ "
        "አድቫንቴጃቸው ውስን ነው!\n\n"
        "ክፍያውን ከፈጸሙ በኋላ እባክዎ <b>የክፍያ ደረሰኝ (ስክሪንሾት)</b> ፎቶ ይላኩ፦"
    )

    await update.message.reply_text(payment_warning, parse_mode="HTML")
    return PAYMENT_RECEIPT


async def get_payment_receipt(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    if not update.message.photo:
        await update.message.reply_text(
            "እባክዎ የክፍያ ደረሰኝ <b>ስክሪንሾት (Photo)</b> ይላኩ፦",
            parse_mode="HTML",
        )
        return PAYMENT_RECEIPT

    receipt_file_id = update.message.photo[-1].file_id
    context.user_data["receipt"] = receipt_file_id
    data = context.user_data
    applicant_user = update.message.from_user

    summary = (
        "📥 <b>አዲስ የምዝገባ ማመልከቻ ደርሷል!</b>\n\n"
        f"👤 <b>ሙሉ ስም:</b> {data.get('full_name')}\n"
        f"📞 <b>ስልክ:</b> {data.get('phone')}\n"
        f"⚧ <b>ጾታ:</b> {data.get('gender')}\n"
        f"🎂 <b>እድሜ:</b> {data.get('age')}\n"
        f"🎓 <b>የትምህርት ደረጃ:</b> {data.get('education')}\n"
        f"💼 <b>የስራ ልምድ:</b> {data.get('experience')}\n"
        f"🗣️ <b>ቋንቋዎች:</b> {data.get('languages')}\n"
        f"📍 <b>ክልል/ከተማ:</b> {data.get('region')}\n"
        f"🏢 <b>ዞን/ክፍለ ከተማ/ወረዳ:</b> {data.get('zone_subcity')}\n"
        f"🏠 <b>የአሁን መኖሪያ አድራሻ:</b> {data.get('current_address')}\n"
        f"📌 <b>የስራ ዘርፍ:</b> {data.get('area_of_work')}\n"
        f"🔗 <b>Telegram User:</b> @{applicant_user.username or 'N/A'} (ID: <code>{applicant_user.id}</code>)"
    )

    try:
        await context.bot.send_message(chat_id=ADMIN_CHAT_ID, text=summary, parse_mode="HTML")
        await context.bot.send_photo(
            chat_id=ADMIN_CHAT_ID,
            photo=data["id_front"],
            caption=f"የመታወቂያ ፊት - {data.get('full_name')}",
        )
        await context.bot.send_photo(
            chat_id=ADMIN_CHAT_ID,
            photo=data["id_back"],
            caption=f"የመታወቂያ ጀርባ - {data.get('full_name')}",
        )
        await context.bot.send_photo(
            chat_id=ADMIN_CHAT_ID,
            photo=data["receipt"],
            caption=f"የክፍያ ደረሰኝ (249 ETB) - {data.get('full_name')}",
        )
    except Exception as e:
        logger.error(f"Failed to send data to admin: {e}")

    await update.message.reply_text(
        "✅ <b>ማመልከቻዎ በተሳካ ሁኔታ ተልኳል!</b>\n\n"
        "ለተሰጡን መረጃዎች በቅንነት እናመሰግናለን። እንደገና ማመልከት ከፈለጉ /start ይላኩ።",
        parse_mode="HTML",
    )

    context.user_data.clear()
    return ConversationHandler.END


async def cancel(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    context.user_data.clear()
    await update.message.reply_text(
        "ምዝገባው ተቋርጧል። በሌላ ጊዜ መቀጠል ሲፈልጉ /start በመላክ እንደገና መጀመር ይችላሉ።",
        reply_markup=ReplyKeyboardRemove(),
    )
    return ConversationHandler.END


def main() -> None:
    application = Application.builder().token(BOT_TOKEN).build()

    conv_handler = ConversationHandler(
        entry_points=[CommandHandler("start", start)],
        states={
            FULL_NAME: [MessageHandler(filters.TEXT & ~filters.COMMAND, get_full_name)],
            PHONE: [MessageHandler(filters.TEXT & ~filters.COMMAND, get_phone)],
            GENDER: [MessageHandler(filters.TEXT & ~filters.COMMAND, get_gender)],
            AGE: [MessageHandler(filters.TEXT & ~filters.COMMAND, get_age)],
            EDUCATION: [MessageHandler(filters.TEXT & ~filters.COMMAND, get_education)],
            EXPERIENCE: [MessageHandler(filters.TEXT & ~filters.COMMAND, get_experience)],
            LANGUAGES: [MessageHandler(filters.TEXT & ~filters.COMMAND, get_languages)],
            REGION: [MessageHandler(filters.TEXT & ~filters.COMMAND, get_region)],
            ZONE_SUBCITY: [MessageHandler(filters.TEXT & ~filters.COMMAND, get_zone_subcity)],
            CURRENT_ADDRESS: [MessageHandler(filters.TEXT & ~filters.COMMAND, get_current_address)],
            AREA_OF_WORK: [MessageHandler(filters.TEXT & ~filters.COMMAND, get_area_of_work)],
            ID_FRONT: [MessageHandler(filters.PHOTO, get_id_front)],
            ID_BACK: [MessageHandler(filters.PHOTO, get_id_back)],
            PAYMENT_RECEIPT: [MessageHandler(filters.PHOTO, get_payment_receipt)],
        },
        fallbacks=[CommandHandler("cancel", cancel), CommandHandler("start", start)],
    )

    application.add_handler(conv_handler)
    print("Bot is running 24/7...")
    application.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
