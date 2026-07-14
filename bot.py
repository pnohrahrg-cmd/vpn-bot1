from telegram import (
    Update,
    InlineKeyboardButton,
    InlineKeyboardMarkup
)

from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes,
    CallbackQueryHandler,
    MessageHandler,
    filters
)

import database
import keyboards

from config import TOKEN, ADMIN_ID, FORCE_JOIN_CHANNELS


waiting_for_config = set()



# بررسی عضویت کانال
async def check_membership(user_id, context):

    for channel in FORCE_JOIN_CHANNELS:

        try:
            member = await context.bot.get_chat_member(
                channel,
                user_id
            )

            if member.status in [
                "left",
                "kicked"
            ]:
                return False

        except Exception:
            return False

    return True



# شروع ربات
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):

    user = update.effective_user


    database.add_user(
        user.id,
        user.username
    )


    joined = await check_membership(
        user.id,
        context
    )


    if not joined:

        keyboard = [

            [
                InlineKeyboardButton(
                    "📢 عضویت در کانال",
                    url="https://t.me/ETHANUS_ST"
                )
            ],

            [
                InlineKeyboardButton(
                    "✅ بررسی عضویت",
                    callback_data="check_join"
                )
            ]

        ]


        await update.message.reply_text(
            "❌ برای استفاده از ربات ابتدا عضو کانال شوید.",
            reply_markup=InlineKeyboardMarkup(keyboard)
        )

        return



    if user.id == ADMIN_ID:

        await update.message.reply_text(
            "🔐 پنل مدیریت",
            reply_markup=keyboards.admin_keyboard()
        )

    else:

        await update.message.reply_text(
            "سلام 👋\nبه ربات دریافت کانفیگ خوش آمدید.",
            reply_markup=keyboards.main_keyboard()
        )





# دکمه ها
async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):

    query = update.callback_query

    user_id = query.from_user.id


    await query.answer()



    # بررسی عضویت

    if query.data == "check_join":

        joined = await check_membership(
            user_id,
            context
        )


        if joined:

            await query.edit_message_text(
                "✅ عضویت تایید شد.\n/start را بزنید."
            )

        else:

            await query.answer(
                "❌ هنوز عضو کانال نیستید.",
                show_alert=True
            )

        return




    # دریافت کانفیگ

    if query.data == "get_config":


        joined = await check_membership(
            user_id,
            context
        )


        if not joined:

            await query.edit_message_text(
                "❌ ابتدا عضو کانال شوید."
            )

            return



        if database.has_received(user_id):

            await query.edit_message_text(
                "⚠️ شما قبلاً کانفیگ دریافت کرده‌اید."
            )

            return



        config = database.get_free_config()


        if not config:

            await query.edit_message_text(
                "❌ کانفیگی موجود نیست."
            )

            return



        config_id, text = config


        database.use_config(
            config_id,
            user_id
        )


        await query.edit_message_text(
            f"✅ کانفیگ شما:\n\n{text}"
        )





    elif query.data == "count_configs":


        count = database.count_configs()


        await query.edit_message_text(
            f"📊 تعداد کانفیگ باقی مانده: {count}"
        )





    elif query.data == "help":


        await query.edit_message_text(
            "ℹ️ برای دریافت کانفیگ ابتدا عضو کانال شوید."
        )





    # افزودن کانفیگ ادمین

    elif query.data == "add_config":


        if user_id != ADMIN_ID:
            return


        waiting_for_config.add(user_id)


        await query.edit_message_text(
            "➕ کانفیگ VLESS را ارسال کنید."
        )





    elif query.data == "admin_count":


        if user_id == ADMIN_ID:


            count = database.count_configs()


            await query.edit_message_text(
                f"📋 کانفیگ آزاد: {count}"
            )





# دریافت کانفیگ از ادمین

async def receive_config(update: Update, context: ContextTypes.DEFAULT_TYPE):

    user_id = update.effective_user.id



    if user_id in waiting_for_config:


        text = update.message.text


        database.add_config(text)


        waiting_for_config.remove(user_id)



        await update.message.reply_text(
            "✅ کانفیگ اضافه شد."
        )





def main():


    database.create_tables()



    app = (
        Application.builder()
        .token(TOKEN)
        .connect_timeout(60)
        .read_timeout(60)
        .write_timeout(60)
        .pool_timeout(60)
        .build()
    )



    app.add_handler(
        CommandHandler(
            "start",
            start
        )
    )


    app.add_handler(
        CallbackQueryHandler(
            button_handler
        )
    )


    app.add_handler(
        MessageHandler(
            filters.TEXT & ~filters.COMMAND,
            receive_config
        )
    )



    print("Bot is running...")


    app.run_polling()





if __name__ == "__main__":
    main()