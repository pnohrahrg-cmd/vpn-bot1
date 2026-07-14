from telegram import InlineKeyboardButton, InlineKeyboardMarkup


# منوی کاربر
def main_keyboard():

    keyboard = [

        [
            InlineKeyboardButton(
                "📥 دریافت کانفیگ",
                callback_data="get_config"
            )
        ],

        [
            InlineKeyboardButton(
                "📊 تعداد کانفیگ باقی‌مانده",
                callback_data="count_configs"
            )
        ],

        [
            InlineKeyboardButton(
                "ℹ️ راهنما",
                callback_data="help"
            )
        ]

    ]

    return InlineKeyboardMarkup(keyboard)



# منوی ادمین
def admin_keyboard():

    keyboard = [

        [
            InlineKeyboardButton(
                "➕ افزودن کانفیگ",
                callback_data="add_config"
            )
        ],

        [
            InlineKeyboardButton(
                "📋 تعداد کانفیگ‌ها",
                callback_data="admin_count"
            )
        ],

        [
            InlineKeyboardButton(
                "👥 تعداد کاربران",
                callback_data="users_count"
            )
        ]

    ]

    return InlineKeyboardMarkup(keyboard)