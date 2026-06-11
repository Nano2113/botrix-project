
import os
import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton

TOKEN = "8665657753:AAHAho0H8kzX1CMuebsyv6lAeucORD6mt-w"

dp = Dispatcher()

MAIN_KB = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="🏢 О компании", callback_data="about")],
        [InlineKeyboardButton(text="💼 Услуги", callback_data="services")],
        [InlineKeyboardButton(text="📈 Как растим бизнес", callback_data="growth")],
        [InlineKeyboardButton(text="⭐ Отзывы", callback_data="reviews")],
        [InlineKeyboardButton(text="🤖 Демо продукта", url="https://t.me/SmartShopDemo_bot")],
        [InlineKeyboardButton(text="📞 Контакты", callback_data="contacts")],
    ]
)

BACK_KB = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="◀️ Назад", callback_data="back")],
    ]
)

@dp.message(CommandStart())
async def start(message: Message):
    text = (
        "🚀 Добро пожаловать в нашу IT-компанию Botrix!\n\n"
        "Мы создаем Telegram-ботов и системы автоматизации для бизнеса.\n"
        "Наши решения могут заменить менеджера, диспетчера и консультанта, "
        "автоматизировать ответы клиентам, оформление заказов и поддержку.\n\n"
        "Выберите раздел ниже:"
    )
    await message.answer(text, reply_markup=MAIN_KB)

@dp.callback_query(F.data == "about")
async def about(callback):
    await callback.message.edit_text(
        "🏢 О КОМПАНИИ\n\n"
        "Мы разрабатываем современные IT-решения для бизнеса:\n"
        "• Telegram-боты\n"
        "• CRM-интеграции\n"
        "• Автоматизация продаж\n"
        "• Онлайн-консультанты\n"
        "• AI-помощники\n\n"
        "Наша цель — сократить расходы и увеличить прибыль клиентов.",
        reply_markup=BACK_KB
    )
    await callback.answer()

@dp.callback_query(F.data == "services")
async def services(callback):
    await callback.message.edit_text(
        "💼 НАШИ УСЛУГИ\n\n"
        "✅ Боты для магазинов\n"
        "✅ Боты для доставки\n"
        "✅ Автоответы клиентам 24/7\n"
        "✅ Каталог товаров с ценами\n"
        "✅ Прием заявок и заказов\n"
        "✅ Интеграция с CRM\n"
        "✅ AI-консультант для бизнеса",
        reply_markup=BACK_KB
    )
    await callback.answer()

@dp.callback_query(F.data == "growth")
async def growth(callback):
    await callback.message.edit_text(
        "📈 КАК МЫ ПОМОГАЕМ РАСТИ БИЗНЕСУ\n\n"
        "• Уменьшаем нагрузку на сотрудников\n"
        "• Автоматизируем рутинные процессы\n"
        "• Ускоряем обработку заявок\n"
        "• Повышаем качество обслуживания клиентов\n"
        "• Работаем 24/7 без выходных\n"
        "• Снижаем операционные расходы",
        reply_markup=BACK_KB
    )
    await callback.answer()

@dp.callback_query(F.data == "reviews")
async def reviews(callback):
    await callback.message.edit_text(
        "⭐ ОТЗЫВЫ\n\n"
        "«После внедрения бота количество обработанных заявок выросло на 60%.»\n\n"
        "«Сэкономили время менеджеров и улучшили сервис.»\n\n"
        "«Клиенты получают ответы мгновенно.»",
        reply_markup=BACK_KB
    )
    await callback.answer()

@dp.callback_query(F.data == "contacts")
async def contacts(callback):
    await callback.message.edit_text(
        "📞 КОНТАКТЫ\n\n"
        "Telegram: @Pulatovnn1\n"
        "Email: botrixuz@gmail.com\n"
        "Телефон: +998958066611\n",
        reply_markup=BACK_KB
    )
    await callback.answer()

@dp.callback_query(F.data == "back")
async def back_to_menu(callback):
    text = (
        "🚀 Добро пожаловать в нашу IT-компанию!\n\n"
        "Мы создаем Telegram-ботов и системы автоматизации для бизнеса.\n"
        "Наши решения могут заменить менеджера, диспетчера и консультанта, "
        "автоматизировать ответы клиентам, оформление заказов и поддержку.\n\n"
        "Выберите раздел ниже:"
    )
    await callback.message.edit_text(text, reply_markup=MAIN_KB)
    await callback.answer()

@dp.message()
async def auto_reply(message: Message):
    text = message.text.lower()

    if "цена" in text:
        await message.answer(
            "💰 Стоимость зависит от задач проекта. "
            "Опишите ваш бизнес, и мы подготовим предложение."
        )
    elif "бот" in text:
        await message.answer(
            "🤖 Мы создаем ботов для продаж, поддержки клиентов и автоматизации бизнеса."
        )
    else:
        await message.answer(
            "Спасибо за сообщение! Менеджер свяжется с вами, "
            "либо воспользуйтесь меню командой /start."
        )

async def main():
    bot = Bot(TOKEN)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
