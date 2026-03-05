
from aiogram import Bot, Dispatcher
from routers import root_router


bot = Bot(token="8375430468:AAEaE_mE4RsULMXv4HfRTvK6879TTLHbnPA")
dp = Dispatcher()

dp.include_router(root_router)


async def run_bot():
    await dp.start_polling(bot)
