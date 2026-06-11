"""
Сохранение и управление данными (JSON база)
"""

import json
import os
from datetime import datetime
from typing import Dict, List, Any
from pathlib import Path


class DatabaseManager:
    """Менеджер для сохранения заказов и заявок"""
    
    def __init__(self, db_folder: str = "data"):
        self.db_folder = Path(db_folder)
        self.db_folder.mkdir(exist_ok=True)
        
        self.orders_file = self.db_folder / "orders.json"
        self.requests_file = self.db_folder / "requests.json"
        self.users_file = self.db_folder / "users.json"
        
        # Создаем файлы если их нет
        self._ensure_files_exist()
    
    def _ensure_files_exist(self):
        """Создает файлы если их нет"""
        for file in [self.orders_file, self.requests_file, self.users_file]:
            if not file.exists():
                file.write_text(json.dumps([], ensure_ascii=False, indent=2))
    
    def _load_json(self, file_path: Path) -> List[Dict]:
        """Загружает JSON"""
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                return json.load(f)
        except (json.JSONDecodeError, FileNotFoundError):
            return []
    
    def _save_json(self, file_path: Path, data: List[Dict]):
        """Сохраняет JSON"""
        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    
    # ============= ЗАКАЗЫ =============
    def save_order(self, user_id: int, order_data: Dict) -> str:
        """Сохраняет заказ и возвращает номер заказа"""
        orders = self._load_json(self.orders_file)
        
        order_number = f"ORD{datetime.now().strftime('%Y%m%d%H%M%S')}"
        
        order = {
            "order_id": order_number,
            "user_id": user_id,
            "timestamp": datetime.now().isoformat(),
            "product": order_data.get("product"),
            "price": order_data.get("price"),
            "customer_name": order_data.get("name"),
            "customer_phone": order_data.get("phone"),
            "delivery_address": order_data.get("address"),
            "status": "new"  # new, processing, shipped, completed
        }
        
        orders.append(order)
        self._save_json(self.orders_file, orders)
        
        return order_number
    
    def get_orders(self) -> List[Dict]:
        """Получает все заказы"""
        return self._load_json(self.orders_file)
    
    def get_user_orders(self, user_id: int) -> List[Dict]:
        """Получает заказы конкретного пользователя"""
        orders = self._load_json(self.orders_file)
        return [order for order in orders if order.get("user_id") == user_id]
    
    # ============= ЗАПРОСЫ/ЗАЯВКИ =============
    def save_request(self, user_id: int, user_name: str, message: str) -> bool:
        """Сохраняет запрос/сообщение от пользователя"""
        requests = self._load_json(self.requests_file)
        
        request = {
            "user_id": user_id,
            "user_name": user_name,
            "message": message,
            "timestamp": datetime.now().isoformat(),
            "is_read": False
        }
        
        requests.append(request)
        self._save_json(self.requests_file, requests)
        return True
    
    def get_unread_requests(self) -> List[Dict]:
        """Получает непрочитанные запросы"""
        requests = self._load_json(self.requests_file)
        return [req for req in requests if not req.get("is_read")]
    
    def get_all_requests(self) -> List[Dict]:
        """Получает все запросы"""
        return self._load_json(self.requests_file)
    
    def mark_request_as_read(self, index: int) -> bool:
        """Отмечает запрос как прочитанный"""
        requests = self._load_json(self.requests_file)
        if 0 <= index < len(requests):
            requests[index]["is_read"] = True
            self._save_json(self.requests_file, requests)
            return True
        return False
    
    # ============= ПОЛЬЗОВАТЕЛИ =============
    def save_user(self, user_id: int, user_data: Dict):
        """Сохраняет данные пользователя"""
        users = self._load_json(self.users_file)
        
        # Проверяем, есть ли пользователь
        user_exists = any(user.get("user_id") == user_id for user in users)
        
        if user_exists:
            # Обновляем существующего пользователя
            for user in users:
                if user.get("user_id") == user_id:
                    user.update(user_data)
                    break
        else:
            # Добавляем нового пользователя
            user_data["user_id"] = user_id
            user_data["first_visit"] = datetime.now().isoformat()
            users.append(user_data)
        
        self._save_json(self.users_file, users)
    
    def get_user(self, user_id: int) -> Dict:
        """Получает данные пользователя"""
        users = self._load_json(self.users_file)
        for user in users:
            if user.get("user_id") == user_id:
                return user
        return None
    
    def get_total_users(self) -> int:
        """Получает количество уникальных пользователей"""
        users = self._load_json(self.users_file)
        return len(users)
    
    def get_total_orders(self) -> int:
        """Получает количество заказов"""
        orders = self._load_json(self.orders_file)
        return len(orders)


# Глобальный экземпляр базы данных
db = DatabaseManager()
