import asyncio
import logging
from aiogram import Bot, Dispatcher, types
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.filters import Command

API_TOKEN = '8328886782:AAHTTB213ui6d7QslJ4wOt3t9PGmi-QVD88'
logging.basicConfig(level=logging.INFO)
bot = Bot(token=API_TOKEN)
dp = Dispatcher()

# ==================== КЛАВИАТУРЫ ====================
def get_main_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🛡️ lite def", callback_data="lite_def")],
        [InlineKeyboardButton(text="⚔️ medium def", callback_data="medium_def")],
        [InlineKeyboardButton(text="👑 vip def", callback_data="vip_def")],
        [InlineKeyboardButton(text="📞 Поддержка", url="https://t.me/fucksmf")]
    ])

def get_payment_keyboard(tariff: str):
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="📲 @send", callback_data=f"choose_send_{tariff}")],
        [InlineKeyboardButton(text="◀️ Назад", callback_data="back_to_main")]
    ])

def get_send_keyboard(tariff: str):
    emoji = "🛡️" if tariff == 'lite' else "⚔️" if tariff == 'medium' else "👑"
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text=f"{emoji} {tariff.upper()} DEF", callback_data=f"show_tariff_{tariff}")],
        [InlineKeyboardButton(text="◀️ К оплате", callback_data=f"back_to_payment_{tariff}")]
    ])

def get_period_keyboard(tariff: str):
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="📅 месяц", callback_data=f"send_{tariff}_month"),
            InlineKeyboardButton(text="♾️ навсегда", callback_data=f"send_{tariff}_forever")
        ],
        [InlineKeyboardButton(text="◀️ К @send", callback_data=f"back_to_send_{tariff}")]
    ])

def get_final_keyboard(tariff: str, period: str):
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="💳 ОПЛАТИТЬ", url=MESSAGES[f"send_{tariff}_{period}"]["url"])],
        [
            InlineKeyboardButton(text="🛡️ Сменить тариф", callback_data="back_to_main"),
            InlineKeyboardButton(text="📅 Сменить период", callback_data=f"back_to_period_{tariff}")
        ]
    ])

# ==================== ТЕКСТЫ СООБЩЕНИЙ ====================
MESSAGES = {
    "lite_def": """🛡️ *lite def*

*В него входят:*
• Защита от любых угроз в интернете
• Решаю любые вопросы с недоброжелателями за вас

*💲 Цена:*
  📅 *месяц* — 100🌟 / 1$
  ♾️ *навсегда* — 300🌟 / 3$

✅ *Также принимаю:* физы, нфт, @send
📞 *По вопросам:* @fucksmf""",

    "medium_def": """⚔️ *medium def*

*В него входят:*
• Защита от любых угроз в интернете
• Решаю любые вопросы с недоброжелателями за вас
• Пробив личностей в зависимости от ситуации
• Зачистка следов

*💲 Цена:*
  📅 *месяц* — 200🌟 / 2$
  ♾️ *навсегда* — 500🌟 / 5$

✅ *Также принимаю:* физы, нфт, @send
📞 *По вопросам:* @fucksmf""",

    "vip_def": """👑 *vip def*

*В него входят:*
• Защита от любых угроз в интернете
• В сети 24/7
• Решаю любые вопросы с недоброзателями за вас
• Дефаю вас кланом
• Пробив личностей в любое время не в зависимости от ситуации
• Зачистка следов
• Подарки
• Добавление в кенты

*💲 Цена:*
  📅 *месяц* — 300🌟 / 3$
  ♾️ *навсегда* — 800🌟 / 8$

✅ *Также принимаю:* физы, нфт, @send
📞 *По вопросам:* @fucksmf""",

    "send_lite_month": {
        "text": """*Оплата: lite def · месяц*

💳 *Сумма:* 100🌟 / 1$
📝 *В комментарии укажите:* lite def месяц, @username

⏱ Активация в течение 5 минут""",
        "url": "http://t.me/send?start=IV3EL8rU2lQf"
    },
    "send_lite_forever": {
        "text": """*Оплата: lite def · навсегда*

💳 *Сумма:* 300🌟 / 3$
📝 *В комментарии укажите:* lite def навсегда, @username

⏱ Активация в течение 5 минут""",
        "url": "http://t.me/send?start=IVfJCPe9eE66"
    },
    "send_medium_month": {
        "text": """*Оплата: medium def · месяц*

💳 *Сумма:* 200🌟 / 2$
📝 *В комментарии укажите:* medium def месяц, @username

⏱ Активация в течение 5 минут""",
        "url": "http://t.me/send?start=IVRNV1Ad57c4"
    },
    "send_medium_forever": {
        "text": """*Оплата: medium def · навсегда*

💳 *Сумма:* 500🌟 / 5$
📝 *В комментарии укажите:* medium def навсегда, @username

⏱ Активация в течение 5 минут""",
        "url": "http://t.me/send?start=IVN1o9Kvx8ov"
    },
    "send_vip_month": {
        "text": """*Оплата: vip def · месяц*

💳 *Сумма:* 300🌟 / 3$
📝 *В комментарии укажите:* vip def месяц, @username

⏱ Активация в течение 5 минут""",
        "url": "http://t.me/send?start=IVAEDL7WXY9A"
    },
    "send_vip_forever": {
        "text": """*Оплата: vip def · навсегда*

💳 *Сумма:* 800🌟 / 8$
📝 *В комментарии укажите:* vip def навсегда, @username

⏱ Активация в течение 5 минут""",
        "url": "http://t.me/send?start=IVOQSMgNlPEz"
    }
}

# ==================== ОБРАБОТЧИКИ ====================
@dp.message(Command("start"))
async def send_welcome(message: types.Message):
    await bot.send_chat_action(message.chat.id, "typing")
    await asyncio.sleep(0.2)
    await message.answer(
        "🏴‍☠️ *Выберите тариф защиты:*",
        parse_mode="Markdown",
        reply_markup=get_main_keyboard()
    )

@dp.callback_query(lambda c: c.data in ['lite_def', 'medium_def', 'vip_def'])
async def process_tariff(callback_query: types.CallbackQuery):
    await callback_query.answer()
    await callback_query.message.answer(
        MESSAGES[callback_query.data],
        parse_mode="Markdown"
    )
    tariff = callback_query.data.split('_')[0]
    await callback_query.message.answer(
        "💳 *Выберите способ оплаты:*",
        parse_mode="Markdown",
        reply_markup=get_payment_keyboard(tariff)
    )

@dp.callback_query(lambda c: c.data.startswith('payment_'))
async def process_payment(callback_query: types.CallbackQuery):
    await callback_query.answer()
    tariff = callback_query.data.split('_')[1]
    await callback_query.message.answer(
        "📲 *Основной способ оплаты:*",
        parse_mode="Markdown",
        reply_markup=get_send_keyboard(tariff)
    )

@dp.callback_query(lambda c: c.data.startswith('choose_send_'))
async def process_choose_send(callback_query: types.CallbackQuery):
    await callback_query.answer()
    tariff = callback_query.data.split('_')[2]
    emoji = "🛡️" if tariff == 'lite' else "⚔️" if tariff == 'medium' else "👑"
    await callback_query.message.answer(
        f"{emoji} *{tariff.upper()} DEF*\n📅 *Выберите период:*",
        parse_mode="Markdown",
        reply_markup=get_period_keyboard(tariff)
    )

@dp.callback_query(lambda c: c.data.startswith('send_'))
async def process_send_final(callback_query: types.CallbackQuery):
    await callback_query.answer()
    parts = callback_query.data.split('_')
    tariff, period = parts[1], parts[2]
    
    message_data = MESSAGES[f"send_{tariff}_{period}"]
    await callback_query.message.answer(
        message_data["text"],
        parse_mode="Markdown",
        reply_markup=get_final_keyboard(tariff, period)
    )

# ==================== КНОПКИ НАЗАД ====================
@dp.callback_query(lambda c: c.data == "back_to_main")
async def back_to_main(callback_query: types.CallbackQuery):
    await callback_query.answer()
    await callback_query.message.answer(
        "🛡️ *Выберите тариф:*",
        parse_mode="Markdown",
        reply_markup=get_main_keyboard()
    )

@dp.callback_query(lambda c: c.data.startswith('back_to_payment_'))
async def back_to_payment(callback_query: types.CallbackQuery):
    await callback_query.answer()
    tariff = callback_query.data.split('_')[3]
    await callback_query.message.answer(
        "💳 *Выберите способ оплаты:*",
        parse_mode="Markdown",
        reply_markup=get_payment_keyboard(tariff)
    )

@dp.callback_query(lambda c: c.data.startswith('back_to_send_'))
async def back_to_send(callback_query: types.CallbackQuery):
    await callback_query.answer()
    tariff = callback_query.data.split('_')[3]
    await callback_query.message.answer(
        "📲 *Основной способ оплаты:*",
        parse_mode="Markdown",
        reply_markup=get_send_keyboard(tariff)
    )

@dp.callback_query(lambda c: c.data.startswith('back_to_period_'))
async def back_to_period(callback_query: types.CallbackQuery):
    await callback_query.answer()
    tariff = callback_query.data.split('_')[3]
    emoji = "🛡️" if tariff == 'lite' else "⚔️" if tariff == 'medium' else "👑"
    await callback_query.message.answer(
        f"{emoji} *{tariff.upper()} DEF*\n📅 *Выберите период:*",
        parse_mode="Markdown",
        reply_markup=get_period_keyboard(tariff)
    )

@dp.callback_query(lambda c: c.data.startswith('show_tariff_'))
async def show_tariff_again(callback_query: types.CallbackQuery):
    await callback_query.answer()
    tariff = callback_query.data.split('_')[2]
    await callback_query.message.answer(
        MESSAGES[f"{tariff}_def"],
        parse_mode="Markdown"
    )

# ==================== ЗАПУСК ====================
async def main():
    print("🤖 Бот запущен")
    await dp.start_polling(bot)

if __name__ == '__main__':
    asyncio.run(main())