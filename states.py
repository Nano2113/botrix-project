"""
Состояния для FSM (Finite State Machine)
"""

from aiogram.fsm.state import State, StatesGroup


class OrderStates(StatesGroup):
    """Состояния для оформления заказа"""
    waiting_for_name = State()
    waiting_for_phone = State()
    waiting_for_address = State()
    waiting_for_confirmation = State()


class AdminStates(StatesGroup):
    """Состояния для администратора"""
    waiting_for_response = State()
