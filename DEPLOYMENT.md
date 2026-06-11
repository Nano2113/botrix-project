# 🚀 РУКОВОДСТВО ПО РАЗВЕРТЫВАНИЮ

## Как запустить бота 24/7 на разных платформах

---

## 1️⃣ VPS (Linux Ubuntu) - РЕКОМЕНДУЕТСЯ

### Шаг 1: Купить VPS
- **Hetzner** - дешево и быстро
- **DigitalOcean** - надежно
- **Linode** - хороший сервис
- **Vultr** - гибкие тарифы

### Шаг 2: Подключиться к серверу
```bash
ssh root@YOUR_SERVER_IP
```

### Шаг 3: Установить Python и git
```bash
apt update
apt install python3 python3-pip python3-venv git -y
```

### Шаг 4: Клонировать проект
```bash
cd /home
git clone https://github.com/ваш-репо/botrix_demo.git
cd botrix_demo
```

### Шаг 5: Установить зависимости
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### Шаг 6: Создать .env
```bash
nano .env
```
Вставьте:
```
BOT_TOKEN=ваш_токен
ADMIN_ID=ваш_айди
```

### Шаг 7: Создать systemd сервис
```bash
sudo nano /etc/systemd/system/smartshop.service
```

Вставьте:
```
[Unit]
Description=Smart Shop Bot
After=network.target

[Service]
Type=simple
User=root
WorkingDirectory=/home/botrix_demo
ExecStart=/home/botrix_demo/venv/bin/python3 /home/botrix_demo/Botrix_Demo_Bot.py
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

### Шаг 8: Запустить сервис
```bash
sudo systemctl enable smartshop
sudo systemctl start smartshop
sudo systemctl status smartshop
```

### Просмотр логов
```bash
sudo journalctl -u smartshop -f
```

---

## 2️⃣ Docker - СОВРЕМЕННЫЙ СПОСОБ

### Создайте Dockerfile
```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["python", "Botrix_Demo_Bot.py"]
```

### Создайте docker-compose.yml
```yaml
version: '3.8'

services:
  bot:
    build: .
    container_name: smartshop_bot
    env_file: .env
    restart: always
    volumes:
      - ./data:/app/data
```

### Запуск
```bash
docker-compose up -d
```

### Просмотр логов
```bash
docker-compose logs -f bot
```

### Остановка
```bash
docker-compose down
```

---

## 3️⃣ Heroku (БЕСПЛАТНО, но медленнее)

### Шаг 1: Установить Heroku CLI
```bash
curl https://cli.heroku.com/install.sh | sh
heroku login
```

### Шаг 2: Создать Procfile
```
worker: python Botrix_Demo_Bot.py
```

### Шаг 3: Инициализировать git
```bash
git init
git add .
git commit -m "Initial commit"
```

### Шаг 4: Создать приложение
```bash
heroku create your-app-name
```

### Шаг 5: Установить переменные
```bash
heroku config:set BOT_TOKEN=your_token
heroku config:set ADMIN_ID=your_id
```

### Шаг 6: Развернуть
```bash
git push heroku main
```

### Шаг 7: Запустить воркер
```bash
heroku ps:scale worker=1
```

### Просмотр логов
```bash
heroku logs -t
```

---

## 4️⃣ AWS Lambda + API Gateway (Serverless)

### Требуется вебхук вместо polling!

Эта конфигурация сложнее, требует изменения кода бота.

Для продвинутых пользователей - смотрите aiogram docs.

---

## 5️⃣ Google Cloud Run (Контейнеризация)

### Шаг 1: Установить Google Cloud SDK
```bash
curl https://sdk.cloud.google.com | bash
```

### Шаг 2: Инициализировать
```bash
gcloud init
```

### Шаг 3: Создать Dockerfile (смотрите раздел Docker выше)

### Шаг 4: Развернуть
```bash
gcloud run deploy smartshop \
  --source . \
  --region europe-west1 \
  --allow-unauthenticated \
  --set-env-vars BOT_TOKEN=your_token,ADMIN_ID=your_id
```

---

## 6️⃣ Альтернатива: Используйте Webhook вместо Polling

Вебхук более эффективен для production, но требует:
1. HTTPS
2. Статический IP
3. Домен
4. SSL сертификат

Это требует изменения кода!

---

## 🔧 СРАВНЕНИЕ ПЛАТФОРМ

| Платформа | Цена | Сложность | 24/7 | Рекомендация |
|-----------|------|-----------|------|--------------|
| VPS Linux | ~$5/мес | Средняя | ✅ | 🏆 Лучший выбор |
| Docker | Зависит | Средняя | ✅ | Современный |
| Heroku | Бесплатно* | Легко | ❌ | Для тестирования |
| AWS Lambda | Дешево | Сложно | ✅ | Для масштаба |
| Google Cloud | Дешево | Средняя | ✅ | Альтернатива AWS |

*Heroku отключил бесплатный tier в ноябре 2022

---

## 🐛 МОНИТОРИНГ И ЛОГИРОВАНИЕ

### Сохранение логов в файл
Измените в Botrix_Demo_Bot.py:

```python
import logging
from logging.handlers import RotatingFileHandler

file_handler = RotatingFileHandler('bot.log', maxBytes=10485760, backupCount=5)
file_handler.setLevel(logging.INFO)
formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
file_handler.setFormatter(formatter)
logger.addHandler(file_handler)
```

### Просмотр логов в реальном времени
```bash
tail -f bot.log
```

---

## 🔐 БЕЗОПАСНОСТЬ ДЛЯ PRODUCTION

1. **Не используйте root**
   ```bash
   useradd -m botuser
   ```

2. **Ограничьте права доступа**
   ```bash
   chmod 700 .env
   ```

3. **Используйте firewall**
   ```bash
   ufw allow 22
   ufw enable
   ```

4. **Обновляйте систему**
   ```bash
   apt update && apt upgrade
   ```

5. **Мониторьте логи**
   ```bash
   journalctl -f
   ```

---

## 📊 МАСШТАБИРОВАНИЕ

Если бот растет:

1. **Используйте Redis** для кеша
2. **PostgreSQL** вместо JSON
3. **Message Queue** (RabbitMQ, Redis)
4. **Load Balancer** для нескольких инстансов
5. **CDN** для медиа файлов

---

## 🆘 РЕШЕНИЕ ПРОБЛЕМ

### Бот не подключается
```bash
# Проверьте интернет
ping google.com

# Проверьте токен
curl https://api.telegram.org/bot<TOKEN>/getMe
```

### Высокое использование CPU
```bash
# Уменьшите частоту polling
# Используйте webhook
```

### Нет памяти
```bash
# Используйте PostgreSQL вместо JSON
# Очищайте старые логи
```

---

## 📞 ПОДДЕРЖКА

Если что-то не работает:
- 📧 info@botrix.uz
- 💬 @botrix_support
- 📚 Смотрите README.md

---

**Выбирайте VPS - это лучший и дешевый вариант! 🚀**
