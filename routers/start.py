
from aiogram import Router, types
from aiogram.types import Message
from aiogram.filters import Command

from data import save_data, get_data

start_router = Router()


@start_router.message(Command("start"))
async def handle_tart(message: Message):
    await message.reply(
        text="Привіт я фінансовий бот.📊 "
             "Просто напиши мені свою витрату, а я запам'ятаю😉"
             "\n\nПриклад: <code>Атб 100</code>"
             f"<a href='https://berg.com.ua/wp-content/finance1.jpg'>\u200b</a>",
        parse_mode="html",
        link_preview_options=types.LinkPreviewOptions(is_disabled=False, show_above_text=True),



    )


