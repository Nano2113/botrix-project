"""
Клавиатуры и кнопки бота
"""

from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton


# ============= ГЛАВНОЕ МЕНЮ =============
def get_main_menu() -> ReplyKeyboardMarkup:
    """Главное меню"""
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="🛍 Каталог товаров")],
            [KeyboardButton(text="🏢 О компании"), KeyboardButton(text="📈 Возможности бота")],
            [KeyboardButton(text="🚚 Доставка"), KeyboardButton(text="⭐ Отзывы")],
            [KeyboardButton(text="📞 Контакты")],
        ],
        resize_keyboard=True,
        one_time_keyboard=False,
    )


# ============= КАТАЛОГ ТОВАРОВ =============
def get_catalog_menu() -> ReplyKeyboardMarkup:
    """Меню каталога товаров"""
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="📱 iPhone 15 Pro — 999$")],
            [KeyboardButton(text="💻 MacBook Air M3 — 1299$")],
            [KeyboardButton(text="🎧 AirPods Pro — 249$")],
            [KeyboardButton(text="⌚ Apple Watch Series 9 — 399$")],
            [KeyboardButton(text="◀️ Назад в меню")],
        ],
        resize_keyboard=True,
    )


def get_product_keyboard() -> InlineKeyboardMarkup:
    """Клавиатура для товара с кнопкой заказа"""
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="🛒 Заказать", callback_data="order_product")],
            [InlineKeyboardButton(text="◀️ К каталогу", callback_data="back_to_catalog")],
        ]
    )


# ============= ПОДТВЕРЖДЕНИЕ ЗАКАЗА =============
def get_order_confirmation_keyboard() -> InlineKeyboardMarkup:
    """Клавиатура подтверждения заказа"""
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="✅ Подтвердить", callback_data="confirm_order"),
                InlineKeyboardButton(text="❌ Отменить", callback_data="cancel_order"),
            ]
        ]
    )


# ============= КЛАВИАТУРА ДЛЯ ОТМЕНЫ =============
def get_cancel_keyboard() -> ReplyKeyboardMarkup:
    """Клавиатура с кнопкой отмены"""
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="❌ Отменить заказ")],
        ],
        resize_keyboard=True,
        one_time_keyboard=False,
    )


# ============= КОНТАКТЫ МЕНЕДЖЕРА =============
def get_manager_contact_keyboard() -> InlineKeyboardMarkup:
    """Клавиатура с контактами менеджера"""
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="💬 Написать в Telegram", url="https://t.me/botrix_support")],
            [InlineKeyboardButton(text="📞 Позвонить", url="tel:+998XXXXXXX")],
        ]
    )
