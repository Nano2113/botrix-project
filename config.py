"""
Конфигурация бота
"""

import os
from dotenv import load_dotenv

load_dotenv()

# Telegram Bot Token
BOT_TOKEN = os.getenv("BOT_TOKEN", "YOUR_BOT_TOKEN_HERE")

# Admin ID для получения заявок
ADMIN_ID = int(os.getenv("ADMIN_ID", "123456789"))

# Данные компании
COMPANY_NAME = "Smart Shop"
COMPANY_PHONE = "+998 XX XXX XX XX"
COMPANY_EMAIL = "info@botrix.uz"
COMPANY_TELEGRAM = "@botrix_support"

# Минимальная стоимость доставки
MIN_DELIVERY_COST = 20000  # сум
