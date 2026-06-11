"""
Обработчики команд для администратора
"""

from aiogram import Router
from aiogram.types import Message
from aiogram.filters import Command

from database import db
from config import ADMIN_ID

admin_router = Router()


@admin_router.message(Command("stats"))
async def admin_stats(message: Message):
    """Показывает статистику для админа"""
    # Проверяем, что это администратор
    if message.from_user.id != ADMIN_ID:
        await message.answer("❌ У вас нет доступа к этой команде.", parse_mode="HTML")
        return
    
    total_users = db.get_total_users()
    total_orders = db.get_total_orders()
    unread_requests = len(db.get_unread_requests())
    
    await message.answer(
        f"📊 <b>СТАТИСТИКА БОТА</b>\n\n"
        f"👥 <b>Всего пользователей:</b> {total_users}\n"
        f"📦 <b>Всего заказов:</b> {total_orders}\n"
        f"💬 <b>Непрочитанных запросов:</b> {unread_requests}\n\n"
        f"Подробную информацию получите командой /orders или /requests",
        parse_mode="HTML"
    )


@admin_router.message(Command("orders"))
async def admin_orders(message: Message):
    """Показывает все заказы для админа"""
    if message.from_user.id != ADMIN_ID:
        await message.answer("❌ У вас нет доступа к этой команде.", parse_mode="HTML")
        return
    
    orders = db.get_orders()
    
    if not orders:
        await message.answer("📦 Нет заказов.", parse_mode="HTML")
        return
    
    # Отправляем информацию о заказах
    text = "📦 <b>ВСЕ ЗАКАЗЫ</b>\n\n"
    
    for order in orders[-10:]:  # Последние 10 заказов
        text += (
            f"📋 <b>ID:</b> {order['order_id']}\n"
            f"👤 <b>Пользователь:</b> {order['customer_name']}\n"
            f"📱 <b>Товар:</b> {order['product']}\n"
            f"💵 <b>Сумма:</b> {order['price']}$\n"
            f"📞 <b>Телефон:</b> {order['customer_phone']}\n"
            f"📍 <b>Адрес:</b> {order['delivery_address']}\n"
            f"🕒 <b>Статус:</b> {order['status']}\n"
            f"⏰ <b>Время:</b> {order['timestamp'][:19]}\n\n"
        )
    
    await message.answer(text, parse_mode="HTML")


@admin_router.message(Command("requests"))
async def admin_requests(message: Message):
    """Показывает все запросы/сообщения от пользователей"""
    if message.from_user.id != ADMIN_ID:
        await message.answer("❌ У вас нет доступа к этой команде.", parse_mode="HTML")
        return
    
    requests = db.get_all_requests()
    
    if not requests:
        await message.answer("💬 Нет запросов.", parse_mode="HTML")
        return
    
    # Отправляем информацию о запросах
    text = "💬 <b>ВСЕ ЗАПРОСЫ ОТ ПОЛЬЗОВАТЕЛЕЙ</b>\n\n"
    
    for idx, req in enumerate(requests[-10:]):  # Последние 10 запросов
        status = "✅ Прочитано" if req.get("is_read") else "🆕 Новое"
        text += (
            f"{status}\n"
            f"👤 <b>Пользователь:</b> {req['user_name']}\n"
            f"💬 <b>Сообщение:</b> {req['message']}\n"
            f"⏰ <b>Время:</b> {req['timestamp'][:19]}\n\n"
        )
    
    await message.answer(text, parse_mode="HTML")


@admin_router.message(Command("help_admin"))
async def admin_help(message: Message):
    """Справка по командам администратора"""
    if message.from_user.id != ADMIN_ID:
        await message.answer("❌ У вас нет доступа к этой команде.", parse_mode="HTML")
        return
    
    await message.answer(
        "🔧 <b>КОМАНДЫ АДМИНИСТРАТОРА</b>\n\n"
        "/stats — Статистика бота\n"
        "/orders — Все заказы\n"
        "/requests — Все запросы от пользователей\n"
        "/help_admin — Справка\n\n"
        "📊 Используйте эти команды для управления ботом!",
        parse_mode="HTML"
    )
