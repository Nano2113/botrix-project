"""
Обработчики команд и сообщений
"""

from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext
from aiogram.filters import Command

from states import OrderStates
from keyboards import (
    get_main_menu, get_catalog_menu, get_product_keyboard,
    get_order_confirmation_keyboard, get_cancel_keyboard
)
from messages import (
    get_welcome_message, get_about_company, get_bot_capabilities,
    get_delivery_info, get_reviews, get_contacts, get_catalog_intro,
    get_auto_responses, PRODUCTS
)
from database import db
from config import ADMIN_ID

# Создаем роутер
router = Router()

# Глобальная переменная для хранения текущего товара
current_order = {}


# ============= КОМАНДА /START =============
@router.message(Command("start"))
async def cmd_start(message: Message):
    """Обработчик команды /start"""
    # Сохраняем пользователя в БД
    db.save_user(
        user_id=message.from_user.id,
        user_data={
            "username": message.from_user.username,
            "first_name": message.from_user.first_name,
            "last_name": message.from_user.last_name,
        }
    )
    
    await message.answer(
        get_welcome_message(),
        reply_markup=get_main_menu(),
        parse_mode="HTML"
    )


# ============= ГЛАВНОЕ МЕНЮ =============
@router.message(F.text == "🛍 Каталог товаров")
async def catalog_menu(message: Message):
    """Показывает меню каталога"""
    await message.answer(
        get_catalog_intro(),
        reply_markup=get_catalog_menu(),
        parse_mode="HTML"
    )


@router.message(F.text == "🏢 О компании")
async def about_company(message: Message):
    """Показывает информацию о компании"""
    await message.answer(
        get_about_company(),
        reply_markup=get_main_menu(),
        parse_mode="HTML"
    )


@router.message(F.text == "📈 Возможности бота")
async def bot_capabilities(message: Message):
    """Показывает возможности бота"""
    await message.answer(
        get_bot_capabilities(),
        reply_markup=get_main_menu(),
        parse_mode="HTML"
    )


@router.message(F.text == "🚚 Доставка")
async def delivery_info(message: Message):
    """Показывает информацию о доставке"""
    await message.answer(
        get_delivery_info(),
        reply_markup=get_main_menu(),
        parse_mode="HTML"
    )


@router.message(F.text == "⭐ Отзывы")
async def reviews(message: Message):
    """Показывает отзывы"""
    await message.answer(
        get_reviews(),
        reply_markup=get_main_menu(),
        parse_mode="HTML"
    )


@router.message(F.text == "📞 Контакты")
async def contacts(message: Message):
    """Показывает контакты"""
    await message.answer(
        get_contacts(),
        reply_markup=get_main_menu(),
        parse_mode="HTML"
    )


# ============= ТОВАРЫ ИЗ КАТАЛОГА =============
@router.message(F.text.contains("iPhone 15 Pro"))
async def show_iphone(message: Message, state: FSMContext):
    """Показывает информацию об iPhone"""
    global current_order
    current_order = {"product_key": "iphone"}
    
    product = PRODUCTS["iphone"]
    await message.answer(
        f"<b>{product['name']}</b>\n\n"
        f"💵 <b>Цена:</b> {product['price']}$\n\n"
        f"{product['description']}\n\n"
        f"<i>Есть вопросы? Свяжитесь с менеджером!</i>",
        reply_markup=get_product_keyboard(),
        parse_mode="HTML"
    )


@router.message(F.text.contains("MacBook Air M3"))
async def show_macbook(message: Message, state: FSMContext):
    """Показывает информацию о MacBook"""
    global current_order
    current_order = {"product_key": "macbook"}
    
    product = PRODUCTS["macbook"]
    await message.answer(
        f"<b>{product['name']}</b>\n\n"
        f"💵 <b>Цена:</b> {product['price']}$\n\n"
        f"{product['description']}\n\n"
        f"<i>Есть вопросы? Свяжитесь с менеджером!</i>",
        reply_markup=get_product_keyboard(),
        parse_mode="HTML"
    )


@router.message(F.text.contains("AirPods Pro"))
async def show_airpods(message: Message, state: FSMContext):
    """Показывает информацию об AirPods"""
    global current_order
    current_order = {"product_key": "airpods"}
    
    product = PRODUCTS["airpods"]
    await message.answer(
        f"<b>{product['name']}</b>\n\n"
        f"💵 <b>Цена:</b> {product['price']}$\n\n"
        f"{product['description']}\n\n"
        f"<i>Есть вопросы? Свяжитесь с менеджером!</i>",
        reply_markup=get_product_keyboard(),
        parse_mode="HTML"
    )


@router.message(F.text.contains("Apple Watch Series 9"))
async def show_watch(message: Message, state: FSMContext):
    """Показывает информацию об Apple Watch"""
    global current_order
    current_order = {"product_key": "watch"}
    
    product = PRODUCTS["watch"]
    await message.answer(
        f"<b>{product['name']}</b>\n\n"
        f"💵 <b>Цена:</b> {product['price']}$\n\n"
        f"{product['description']}\n\n"
        f"<i>Есть вопросы? Свяжитесь с менеджером!</i>",
        reply_markup=get_product_keyboard(),
        parse_mode="HTML"
    )


# ============= КНОПКИ CALLBACK =============
@router.callback_query(F.data == "order_product")
async def order_product(callback: CallbackQuery, state: FSMContext):
    """Начинает оформление заказа"""
    global current_order
    
    await callback.answer()
    
    if "product_key" not in current_order:
        await callback.message.answer(
            "❌ Ошибка! Пожалуйста, выберите товар снова.",
            parse_mode="HTML"
        )
        return
    
    product_key = current_order["product_key"]
    product = PRODUCTS[product_key]
    
    current_order["name"] = product["name"]
    current_order["price"] = product["price"]
    
    await callback.message.answer(
        f"✅ Вы выбрали: <b>{product['name']}</b>\n\n"
        f"Давайте оформим заказ!\n\n"
        f"Пожалуйста, укажите ваше <b>имя</b>:",
        reply_markup=get_cancel_keyboard(),
        parse_mode="HTML"
    )
    
    await state.set_state(OrderStates.waiting_for_name)


@router.callback_query(F.data == "back_to_catalog")
async def back_to_catalog(callback: CallbackQuery):
    """Возвращает в каталог"""
    await callback.answer()
    await callback.message.answer(
        get_catalog_intro(),
        reply_markup=get_catalog_menu(),
        parse_mode="HTML"
    )


@router.callback_query(F.data == "confirm_order")
async def confirm_order(callback: CallbackQuery, state: FSMContext):
    """Подтверждает заказ"""
    global current_order
    
    await callback.answer()
    
    # Сохраняем заказ в БД
    order_id = db.save_order(
        user_id=callback.from_user.id,
        order_data=current_order
    )
    
    # Отправляем подтверждение пользователю
    await callback.message.answer(
        f"✅ <b>Спасибо за заказ!</b>\n\n"
        f"📋 <b>Номер заказа:</b> #{order_id}\n"
        f"📱 <b>Товар:</b> {current_order['name']}\n"
        f"💵 <b>Сумма:</b> {current_order['price']}$\n\n"
        f"Наш менеджер свяжется с вами в ближайшее время.\n\n"
        f"Спасибо за покупку! 😊",
        reply_markup=get_main_menu(),
        parse_mode="HTML"
    )
    
    # Отправляем уведомление администратору
    await callback.bot.send_message(
        chat_id=ADMIN_ID,
        text=f"🆕 <b>НОВЫЙ ЗАКАЗ!</b>\n\n"
             f"📋 <b>ID заказа:</b> {order_id}\n"
             f"👤 <b>Пользователь:</b> {callback.from_user.first_name} (@{callback.from_user.username})\n"
             f"📱 <b>Товар:</b> {current_order['name']}\n"
             f"💵 <b>Сумма:</b> {current_order['price']}$\n"
             f"👤 <b>Имя:</b> {current_order['name_customer']}\n"
             f"📞 <b>Телефон:</b> {current_order['phone']}\n"
             f"📍 <b>Адрес:</b> {current_order['address']}",
        parse_mode="HTML"
    )
    
    current_order = {}
    await state.clear()


@router.callback_query(F.data == "cancel_order")
async def cancel_order(callback: CallbackQuery, state: FSMContext):
    """Отменяет заказ"""
    global current_order
    
    await callback.answer()
    current_order = {}
    
    await callback.message.answer(
        "❌ Заказ отменен.\n\n"
        "Выберите действие:",
        reply_markup=get_main_menu(),
        parse_mode="HTML"
    )
    
    await state.clear()


# ============= ФОРМА ЗАКАЗА =============
@router.message(OrderStates.waiting_for_name)
async def process_order_name(message: Message, state: FSMContext):
    """Обрабатывает имя клиента"""
    global current_order
    
    if message.text == "❌ Отменить заказ":
        current_order = {}
        await message.answer(
            "Заказ отменен. Выберите действие:",
            reply_markup=get_main_menu(),
            parse_mode="HTML"
        )
        await state.clear()
        return
    
    current_order["name_customer"] = message.text
    
    await message.answer(
        f"👤 Имя: <b>{message.text}</b>\n\n"
        f"Теперь укажите ваш <b>номер телефона</b>:",
        reply_markup=get_cancel_keyboard(),
        parse_mode="HTML"
    )
    
    await state.set_state(OrderStates.waiting_for_phone)


@router.message(OrderStates.waiting_for_phone)
async def process_order_phone(message: Message, state: FSMContext):
    """Обрабатывает телефон клиента"""
    global current_order
    
    if message.text == "❌ Отменить заказ":
        current_order = {}
        await message.answer(
            "Заказ отменен. Выберите действие:",
            reply_markup=get_main_menu(),
            parse_mode="HTML"
        )
        await state.clear()
        return
    
    current_order["phone"] = message.text
    
    await message.answer(
        f"📞 Телефон: <b>{message.text}</b>\n\n"
        f"Укажите <b>адрес доставки</b>:",
        reply_markup=get_cancel_keyboard(),
        parse_mode="HTML"
    )
    
    await state.set_state(OrderStates.waiting_for_address)


@router.message(OrderStates.waiting_for_address)
async def process_order_address(message: Message, state: FSMContext):
    """Обрабатывает адрес доставки"""
    global current_order
    
    if message.text == "❌ Отменить заказ":
        current_order = {}
        await message.answer(
            "Заказ отменен. Выберите действие:",
            reply_markup=get_main_menu(),
            parse_mode="HTML"
        )
        await state.clear()
        return
    
    current_order["address"] = message.text
    
    # Показываем сводку заказа
    await message.answer(
        f"📋 <b>СВОДКА ЗАКАЗА</b>\n\n"
        f"📱 <b>Товар:</b> {current_order['name']}\n"
        f"💵 <b>Цена:</b> {current_order['price']}$\n\n"
        f"👤 <b>Имя:</b> {current_order['name_customer']}\n"
        f"📞 <b>Телефон:</b> {current_order['phone']}\n"
        f"📍 <b>Адрес:</b> {current_order['address']}\n\n"
        f"Все верно? Подтвердите заказ:",
        reply_markup=get_order_confirmation_keyboard(),
        parse_mode="HTML"
    )
    
    await state.set_state(OrderStates.waiting_for_confirmation)


# ============= НАЗАД В МЕНЮ =============
@router.message(F.text == "◀️ Назад в меню")
async def back_to_main_menu(message: Message):
    """Возвращает в главное меню"""
    await message.answer(
        "Вы вернулись в главное меню 👇",
        reply_markup=get_main_menu(),
        parse_mode="HTML"
    )


# ============= АВТООТВЕТЧИК =============
@router.message()
async def auto_responder(message: Message):
    """Автоответчик на ключевые слова"""
    # Сохраняем все запросы в БД
    db.save_request(
        user_id=message.from_user.id,
        user_name=message.from_user.first_name or "Unknown",
        message=message.text
    )
    
    # Получаем автоответы
    auto_responses = get_auto_responses()
    
    # Проверяем ключевые слова (регистронезависимо)
    message_lower = message.text.lower()
    
    for keyword, response in auto_responses.items():
        if keyword in message_lower:
            await message.answer(
                response,
                reply_markup=get_main_menu(),
                parse_mode="HTML"
            )
            return
    
    # Если ключевое слово не найдено, показываем справку
    await message.answer(
        "ℹ️ <b>Я - демо-бот Smart Shop!</b>\n\n"
        "Я не понимаю эту команду 🤔\n\n"
        "📱 Напишите одно из ключевых слов:\n"
        "• <b>цена</b> — узнать цены\n"
        "• <b>доставка</b> — условия доставки\n"
        "• <b>менеджер</b> — связаться с менеджером\n"
        "• <b>скидка</b> — текущие акции\n"
        "• <b>помощь</b> — справка\n\n"
        "Или выберите раздел в меню 👇",
        reply_markup=get_main_menu(),
        parse_mode="HTML"
    )
