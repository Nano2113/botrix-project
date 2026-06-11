"""
Примеры расширения бота
Используйте эти примеры для добавления новой функциональности
"""

# ============= ПРИМЕР 1: ДОБАВИТЬ НОВЫЙ ТОВАР =============
"""
Шаг 1: Добавьте товар в messages.py

PRODUCTS = {
    # ... существующие товары ...
    "ipad": {
        "name": "📱 iPad Pro",
        "price": 1099,
        "description": "Мощный планшет для работы и творчества.\n\n"
                       "🎯 Особенности:\n"
                       "• 12.9-дюймовый XDR дисплей\n"
                       "• Процессор M2\n"
                       "• 8GB/12GB оперативная память\n"
                       "• Поддержка Apple Pencil\n"
                       "• Проф. камеры",
        "emoji": "📱"
    }
}

Шаг 2: Добавьте обработчик в handlers.py

@router.message(F.text.contains("iPad Pro"))
async def show_ipad(message: Message, state: FSMContext):
    global current_order
    current_order = {"product_key": "ipad"}
    
    product = PRODUCTS["ipad"]
    await message.answer(
        f"<b>{product['name']}</b>\n\n"
        f"💵 <b>Цена:</b> {product['price']}$\n\n"
        f"{product['description']}\n\n"
        f"<i>Есть вопросы? Свяжитесь с менеджером!</i>",
        reply_markup=get_product_keyboard(),
        parse_mode="HTML"
    )

Шаг 3: Добавьте кнопку в keyboards.py

def get_catalog_menu() -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="📱 iPhone 15 Pro — 999$")],
            [KeyboardButton(text="💻 MacBook Air M3 — 1299$")],
            [KeyboardButton(text="📱 iPad Pro — 1099$")],  # НОВАЯ СТРОКА
            # ... остальное ...
        ],
        resize_keyboard=True,
    )
"""


# ============= ПРИМЕР 2: ДОБАВИТЬ НОВЫЙ РАЗДЕЛ МЕНЮ =============
"""
Шаг 1: Добавьте функцию сообщения в messages.py

def get_promotions() -> str:
    return '''🎉 <b>АКЦИИ И СПЕЦПРЕДЛОЖЕНИЯ</b>
    
На все товары сейчас скидка 10%!

🎁 Акция на закупку:
• При покупке 3 товаров — 15% скидка
• При покупке 5 товаров — 20% скидка

⏰ Спешите! Акция действует до 31 декабря.
    '''

Шаг 2: Добавьте кнопку в keyboards.py

def get_main_menu() -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="🛍 Каталог товаров")],
            [KeyboardButton(text="🏢 О компании"), KeyboardButton(text="📈 Возможности бота")],
            [KeyboardButton(text="🚚 Доставка"), KeyboardButton(text="⭐ Отзывы")],
            [KeyboardButton(text="🎉 Акции"), KeyboardButton(text="📞 Контакты")],  # НОВАЯ КНОПКА
        ],
        resize_keyboard=True,
        one_time_keyboard=False,
    )

Шаг 3: Добавьте обработчик в handlers.py

@router.message(F.text == "🎉 Акции")
async def promotions(message: Message):
    await message.answer(
        get_promotions(),
        reply_markup=get_main_menu(),
        parse_mode="HTML"
    )
"""


# ============= ПРИМЕР 3: ДОБАВИТЬ ПЛАТЕЖИ (Stripe) =============
"""
Установите библиотеку:
pip install stripe

В handlers.py добавьте:

import stripe

stripe.api_key = "your_stripe_secret_key"

@router.callback_query(F.data == "pay_with_stripe")
async def pay_with_stripe(callback: CallbackQuery):
    try:
        # Создайте платеж
        session = stripe.checkout.Session.create(
            payment_method_types=['card'],
            line_items=[{
                'price_data': {
                    'currency': 'usd',
                    'product_data': {
                        'name': current_order['name'],
                    },
                    'unit_amount': int(current_order['price'] * 100),
                },
                'quantity': 1,
            }],
            mode='payment',
            success_url='https://yourdomain.com/success',
            cancel_url='https://yourdomain.com/cancel',
        )
        
        await callback.message.answer(
            f"Перейдите по ссылке для оплаты: {session.url}"
        )
    except Exception as e:
        await callback.message.answer(f"Ошибка при создании платежа: {str(e)}")
"""


# ============= ПРИМЕР 4: ИНТЕГРАЦИЯ С РЕАЛЬНОЙ БД (PostgreSQL) =============
"""
Установите:
pip install psycopg2-binary sqlalchemy

Создайте новый файл db_postgres.py:

from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime

DATABASE_URL = "postgresql://user:password@localhost/botrix_db"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

class Order(Base):
    __tablename__ = "orders"
    
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer)
    product_name = Column(String)
    price = Column(Float)
    customer_name = Column(String)
    phone = Column(String)
    address = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)

# Создайте таблицы
Base.metadata.create_all(bind=engine)

# Используйте в handlers.py
from db_postgres import SessionLocal, Order

db = SessionLocal()
order = Order(
    user_id=message.from_user.id,
    product_name=current_order['name'],
    price=current_order['price'],
    customer_name=current_order['name_customer'],
    phone=current_order['phone'],
    address=current_order['address']
)
db.add(order)
db.commit()
"""


# ============= ПРИМЕР 5: ДОБАВИТЬ ЛОГИРОВАНИЕ В ФАЙЛ =============
"""
В Botrix_Demo_Bot.py измените логирование:

import logging
from logging.handlers import RotatingFileHandler

# Создайте обработчик для файла
file_handler = RotatingFileHandler(
    'bot.log',
    maxBytes=10485760,  # 10MB
    backupCount=5
)
file_handler.setLevel(logging.INFO)

# Форматирование
formatter = logging.Formatter(
    '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
file_handler.setFormatter(formatter)

# Добавьте к логгеру
logger = logging.getLogger(__name__)
logger.addHandler(file_handler)
"""


# ============= ПРИМЕР 6: УВЕДОМЛЕНИЯ ВИА WEBHOOK =============
"""
Отправляйте уведомления о заказах на ваш сервер:

pip install requests

В handlers.py:

import requests
import json

WEBHOOK_URL = "https://your-server.com/webhook/orders"

@router.callback_query(F.data == "confirm_order")
async def confirm_order(callback: CallbackQuery, state: FSMContext):
    # ... существующий код ...
    
    # Отправьте webhook
    try:
        webhook_data = {
            "order_id": order_id,
            "user_id": callback.from_user.id,
            "product": current_order['name'],
            "price": current_order['price'],
            "customer_name": current_order['name_customer'],
            "phone": current_order['phone'],
            "address": current_order['address']
        }
        
        response = requests.post(
            WEBHOOK_URL,
            json=webhook_data,
            headers={"Content-Type": "application/json"}
        )
        
        if response.status_code != 200:
            logger.error(f"Webhook error: {response.text}")
    except Exception as e:
        logger.error(f"Webhook error: {str(e)}")
"""


# ============= ПРИМЕР 7: ДОБАВИТЬ ОТСЛЕЖИВАНИЕ ЗАКАЗОВ =============
"""
В messages.py добавьте:

def get_order_status(order_id: str) -> str:
    orders = db.get_orders()
    for order in orders:
        if order['order_id'] == order_id:
            status_map = {
                'new': '🆕 Новый заказ',
                'processing': '⚙️ В обработке',
                'shipped': '🚚 В пути',
                'completed': '✅ Доставлен'
            }
            return status_map.get(order['status'], 'Неизвестно')
    return "Заказ не найден"

В handlers.py добавьте:

@router.message(Command("track"))
async def track_order(message: Message):
    await message.answer(
        "Введите номер заказа (например, #ORD20240101120000):"
    )
    # Реализуйте FSM для получения номера заказа
"""


print("""
📚 ПРИМЕРЫ РАСШИРЕНИЯ БОТА

Используйте эти примеры для:
✅ Добавления новых товаров
✅ Создания новых разделов меню
✅ Интеграции платежей
✅ Подключения к реальной БД
✅ Логирования
✅ Webhooks
✅ Отслеживания заказов

Каждый пример готов к использованию!
""")
