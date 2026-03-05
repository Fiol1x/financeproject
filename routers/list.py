
import json
from aiogram import Router
from aiogram.types import Message
from aiogram.filters import Command

from data import save_data, get_data

list_router = Router()

@list_router.message(Command("list"))
async def handle_list(message: Message):
    try:
        with open("data.json", "r", encoding="utf-8") as file:
            data = json.load(file)
    except Exception:
        return await message.reply("Данні не найдені")

    user_id = str(message.from_user.id)

    if user_id not in data or not data[user_id]:
        return await message.reply("Данних немає")

    text = "Твої данні:\n\n"
    total = 0

    for item in data[user_id]:
        text += (
            f"{item['name']}- "
            f"{item['price']}\n"
            f"Категория: {item['category']}\n\n"
        )
        total += item["price"]

    text += f"Загальна сумма💸:{total}"

    await message.reply(text, total, parse_mode="html")
