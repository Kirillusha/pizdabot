import requests
import re
from pyrogram import Client, filters
from pyrogram.types import Message, InlineKeyboardButton, InlineKeyboardMarkup
from assistant import ElenaAssistant

# Замените эти значения своими данными
API_URL = "http://127.0.0.1:8000/userbots/"  # Адрес вашего FastAPI сервера
API_ID = "21732476"  # ID вашего Telegram API
API_HASH = "3073e335413c60e8074a55fe1f244c2e"  # Хэш вашего Telegram API
BOT_TOKEN = "8419691052:AAHsFFfkk4j4WraD8ck40utuvkvL7EpE5uw"  # Токен вашего Telegram-бота

app = Client("my_bot", api_id=API_ID, api_hash=API_HASH, bot_token=BOT_TOKEN)
assistant = ElenaAssistant()  # Создаем экземпляр ассистента

# Функция для кнопочного меню
def start_buttons():
    keyboard = [
        [
            InlineKeyboardButton("Добавить юзербота", callback_data="add_userbot"),
            InlineKeyboardButton("Список юзерботов", callback_data="list_userbots"),
        ],
        [
            InlineKeyboardButton("Удалить юзербота", callback_data="delete_userbot"),
            InlineKeyboardButton("Помощь", callback_data="help"),
        ],
    ]
    return InlineKeyboardMarkup(keyboard)

@app.on_message(filters.command("start"))
def start(client, message: Message):
    """Команда для приветствия с кнопками."""
    client.send_message(
        message.chat.id,
        "Привет! Я Елена, ваша помощница по управлению юзерботами. Выберите действие:",
        reply_markup=start_buttons(),
    )

@app.on_callback_query()
def handle_buttons(client, callback_query):
    """Обработка нажатий на кнопки."""
    action = callback_query.data
    chat_id = callback_query.message.chat.id

    if action == "add_userbot":
        client.send_message(chat_id, "Напишите информацию о юзерботе в формате: имя, api_id, api_hash, session_name.")
    
    elif action == "list_userbots":
        response = requests.get(API_URL)
        if response.status_code == 200:
            bots = response.json()
            bot_list = "\n".join([f"{bot[1]} (ID: {bot[0]})" for bot in bots]) if bots else "Нет активных юзерботов."
            client.send_message(chat_id, bot_list)
    
    elif action == "delete_userbot":
        client.send_message(chat_id, "Напишите ID юзербота, которого хотите удалить.")
    
    elif action == "help":
        client.send_message(chat_id, "Я могу помочь с управлением юзерботами. Просто задайте свой вопрос!")

@app.on_message(filters.text)
def handle_message(client, message: Message):
    """Обработка текстовых сообщений, если они не являются командами."""
    user_query = message.text.strip()  # Удаляем пробелы
    
    if not user_query:
        return  # Игнорируем пустые сообщения

    # Получаем ответ от "Елены" на заданный вопрос
    response_text = assistant.get_response(user_query)

    # Проверяем команду и определяем действие на основе намерения пользователя
    if "включить" in user_query.lower() and "юзербота" in user_query.lower():
        bot_id = extract_bot_id(user_query)
        if bot_id:
            client.send_message(
                message.chat.id,
                "Елена предлагает включить юзербота. Подтвердите действие.",
                reply_markup=confirmation_buttons(bot_id, "start")
            )
        else:
            response_text = "Пожалуйста, укажите корректный ID юзербота для включения."

    elif "удалить" in user_query.lower() and "юзербота" in user_query.lower():
        bot_id = extract_bot_id(user_query)
        if bot_id:
            client.send_message(
                message.chat.id,
                "Елена предлагает удалить юзербота. Подтвердите действие.",
                reply_markup=confirmation_buttons(bot_id, "delete")
            )
        else:
            response_text = "Пожалуйста, укажите корректный ID юзербота для удаления."

    client.send_message(message.chat.id, response_text)

def confirmation_buttons(bot_id, action_type):
    """Создание кнопок для подтверждения действий."""
    keyboard = [
        [
            InlineKeyboardButton("Принять", callback_data=f"confirm_{action_type}_{bot_id}"),
            InlineKeyboardButton("Скрыть", callback_data="cancel"),
        ],
    ]
    return InlineKeyboardMarkup(keyboard)

@app.on_callback_query()
def handle_bot_actions(client, callback_query):
    """Обработка действий с юзерботами."""
    action = callback_query.data
    chat_id = callback_query.message.chat.id

    if action.startswith("confirm_start_"):
        bot_id = action.split("_")[-1]
        enable_userbot(bot_id)  # Ваша функция включения юзербота
        client.send_message(chat_id, f"Юзербот с ID {bot_id} был включен!")

    elif action.startswith("confirm_delete_"):
        bot_id = action.split("_")[-1]
        delete_userbot(bot_id)  # Ваша функция удаления юзербота
        client.send_message(chat_id, f"Юзербот с ID {bot_id} был удален!")

    elif action == "cancel":
        client.send_message(chat_id, "Действие отменено.")

# Ваша функция для включения юзербота
def enable_userbot(bot_id):
    # Здесь реализуйте логику для включения юзербота по ID
    requests.post(f"{API_URL}{bot_id}/start")  # Пример запроса к API для включения юзербота

# Ваша функция для удаления юзербота
def delete_userbot(bot_id):
    # Здесь реализуйте логику для удаления юзербота по ID
    requests.delete(f"{API_URL}{bot_id}")

def extract_bot_id(user_query):
    # Реализуйте логику для извлечения ID юзербота из запроса
    words = user_query.split()
    for word in words:
        if word.isdigit():  # Если слово состоит только из цифр
            return word
    return None

app.run()