"""
Smart Shop Demo Bot v1.0
Демонстрационный Telegram-бот от компании BOTRIX
для показа возможностей автоматизации бизнеса.

Использует: aiogram 3.x
Разработано: BOTRIX (автоматизация бизнеса и AI-решения)
"""

import asyncio
import logging
from aiogram import Dispatcher, Bot
from aiogram.types import BotCommand, BotCommandScopeDefault

from config import BOT_TOKEN
from handlers import router
from admin_handlers import admin_router

# ============= ЛОГИРОВАНИЕ =============
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


# ============= ИНИЦИАЛИЗАЦИЯ БОТА =============
async def set_bot_commands(bot: Bot):
    """Устанавливает команды бота"""
    commands = [
        BotCommand(command="start", description="🚀 Начать работу с ботом"),
        BotCommand(command="help", description="❓ Справка и помощь"),
        BotCommand(command="catalog", description="🛍 Каталог товаров"),
        BotCommand(command="contacts", description="📞 Контакты"),
    ]
    
    await bot.set_my_commands(commands, scope=BotCommandScopeDefault())


async def on_startup(bot: Bot):
    """Событие при запуске бота"""
    logger.info("🚀 Smart Shop Bot запущен!")
    logger.info("📱 Демонстрационный бот от компании BOTRIX")
    await set_bot_commands(bot)


async def on_shutdown(bot: Bot):
    """Событие при остановке бота"""
    logger.info("🛑 Smart Shop Bot остановлен")


async def main():
    """Главная функция"""
    # Создаем бота и диспетчер
    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()
    
    # Регистрируем роутеры
    dp.include_router(admin_router)
    dp.include_router(router)
    
    # События
    dp.startup.register(on_startup)
    dp.shutdown.register(on_shutdown)
    
    # Удаляем вебхук (если был) и запускаем polling
    try:
        await bot.delete_webhook(drop_pending_updates=True)
        logger.info("📡 Запуск polling режима...")
        await dp.start_polling(bot)
    finally:
        await bot.session.close()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logger.info("⚠️ Бот остановлен пользователем")
