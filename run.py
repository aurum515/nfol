import asyncio
import logging
import aiogram
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
import aiohttp
import os
from dotenv import load_dotenv


logging.basicConfig(level=logging.INFO)

load_dotenv()

LOCAL_SERVER_URL = "http://localhost:8080"


BOT_TOKEN = os.getenv("BOT_TOKEN")


bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def start_command(message: types.Message):
    await message.answer("Пр, отправь сообщение")


@dp.message()
async def localhost(message: types.Message):
    payload = {
        "user_id": message.from_user.id,
        "text": message.text
    }

    try:
        async with aiohttp.ClientSession() as session:
            async with session.post(LOCAL_SERVER_URL, json=payload) as response:
                if response.status == 200:
                    await message.answer("Данные успешно отправлены на сервер!")
                else:
                    await message.answer(f"⚠️ Сервер ответил ошибкой (Код: {response.status})")
                
    except aiohttp.ClientConnectionError:
        logging.error("Ошибка подключения")
        await message.answer("Не удалось подключиться к серверу")


async def main():
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())