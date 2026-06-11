"""
Проверка конфигурации бота перед запуском
Запустите: python check_config.py
"""

import os
import sys
from pathlib import Path

def check_python_version():
    """Проверяет версию Python"""
    print("✓ Проверка версии Python...")
    version = sys.version_info
    print(f"  Python версия: {version.major}.{version.minor}.{version.micro}")
    
    if version.major < 3 or (version.major == 3 and version.minor < 9):
        print("  ❌ ОШИБКА: Требуется Python 3.9 или выше")
        return False
    
    print("  ✅ Python версия OK")
    return True


def check_dependencies():
    """Проверяет зависимости"""
    print("\n✓ Проверка зависимостей...")
    
    required = ['aiogram', 'dotenv']
    missing = []
    
    for package in required:
        try:
            __import__(package if package != 'dotenv' else 'dotenv')
            print(f"  ✅ {package} установлен")
        except ImportError:
            print(f"  ❌ {package} НЕ установлен")
            missing.append(package)
    
    if missing:
        print(f"\n  Установите зависимости:")
        print(f"  pip install -r requirements.txt")
        return False
    
    return True


def check_env_file():
    """Проверяет файл .env"""
    print("\n✓ Проверка файла .env...")
    
    env_file = Path(".env")
    
    if not env_file.exists():
        print("  ❌ Файл .env НЕ найден")
        print("  Создайте его из .env.example:")
        print("  cp .env.example .env  # Linux/Mac")
        print("  copy .env.example .env  # Windows")
        return False
    
    print("  ✅ Файл .env найден")
    
    # Проверяем переменные
    from dotenv import load_dotenv
    load_dotenv()
    
    bot_token = os.getenv("BOT_TOKEN")
    admin_id = os.getenv("ADMIN_ID")
    
    if not bot_token or bot_token == "YOUR_BOT_TOKEN_HERE":
        print("  ❌ BOT_TOKEN не установлен или имеет значение по умолчанию")
        print("     Получите токен от @BotFather в Telegram")
        return False
    
    if not admin_id or admin_id == "123456789":
        print("  ❌ ADMIN_ID не установлен или имеет значение по умолчанию")
        print("     Получите ваш ID от @userinfobot в Telegram")
        return False
    
    print(f"  ✅ BOT_TOKEN установлен (первые 10 символов): {bot_token[:10]}...")
    print(f"  ✅ ADMIN_ID установлен: {admin_id}")
    
    return True


def check_modules():
    """Проверяет все модули бота"""
    print("\n✓ Проверка модулей бота...")
    
    modules = [
        'config',
        'states',
        'keyboards',
        'messages',
        'database',
        'handlers',
        'admin_handlers'
    ]
    
    all_ok = True
    for module in modules:
        try:
            __import__(module)
            print(f"  ✅ {module}.py")
        except ImportError as e:
            print(f"  ❌ {module}.py - ОШИБКА: {e}")
            all_ok = False
    
    return all_ok


def check_data_folder():
    """Проверяет папку data"""
    print("\n✓ Проверка папки data...")
    
    data_folder = Path("data")
    if not data_folder.exists():
        print("  📁 Создаю папку data...")
        data_folder.mkdir()
        print("  ✅ Папка data создана")
    else:
        print("  ✅ Папка data существует")
    
    return True


def test_bot_token():
    """Проверяет валидность токена"""
    print("\n✓ Проверка токена бота...")
    
    import asyncio
    from aiogram import Bot
    
    from config import BOT_TOKEN
    
    async def check():
        bot = Bot(token=BOT_TOKEN)
        try:
            me = await bot.get_me()
            print(f"  ✅ Токен валидный")
            print(f"     Имя бота: @{me.username}")
            print(f"     ID бота: {me.id}")
            await bot.session.close()
            return True
        except Exception as e:
            print(f"  ❌ Токен НЕВАЛИДНЫЙ: {e}")
            return False
    
    try:
        result = asyncio.run(check())
        return result
    except Exception as e:
        print(f"  ❌ Ошибка при проверке токена: {e}")
        return False


def main():
    """Главная функция проверки"""
    print("=" * 50)
    print("🔍 ПРОВЕРКА КОНФИГУРАЦИИ SMART SHOP BOT")
    print("=" * 50)
    
    checks = [
        ("Python версия", check_python_version()),
        ("Зависимости", check_dependencies()),
        ("Файл .env", check_env_file()),
        ("Модули бота", check_modules()),
        ("Папка data", check_data_folder()),
    ]
    
    # Проверка токена (последняя, т.к. требует подключения)
    try:
        print("\n✓ Проверка токена бота (требуется интернет)...")
        token_ok = test_bot_token()
        checks.append(("Токен бота", token_ok))
    except Exception as e:
        print(f"  ⚠️  Не удалось проверить токен: {e}")
        print("     (Это может быть из-за отсутствия интернета)")
        checks.append(("Токен бота", False))
    
    # Итоги
    print("\n" + "=" * 50)
    print("📊 ИТОГИ ПРОВЕРКИ:")
    print("=" * 50)
    
    all_ok = True
    for name, status in checks:
        status_text = "✅ ОК" if status else "❌ ОШИБКА"
        print(f"{status_text} - {name}")
        if not status:
            all_ok = False
    
    print("=" * 50)
    
    if all_ok:
        print("\n🎉 ВСЕ ПРОВЕРКИ ПРОЙДЕНЫ!")
        print("\nТеперь вы можете запустить бота:")
        print("python Botrix_Demo_Bot.py")
        return 0
    else:
        print("\n❌ ЕСТЬ ОШИБКИ, ИСПРАВЬТЕ ИХ ПО ВЫШЕ")
        print("\nПрочитайте QUICK_START.md для подробной инструкции")
        return 1


if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)
