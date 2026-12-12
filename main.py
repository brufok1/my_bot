import asyncio
import os
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command

TOKEN = os.getenv("BOT_TOKEN")

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    await message.answer("Привет! Я запущен на хостинге Bothost и готов к работе.")

@dp.message(Command("info"))
async def cmd_start(message: types.Message):
    await message.answer("Это мой первый бот)")
@dp.message()
async def echo_message(message: types.Message):
    if message.text:
        await message.answer(f"Ты написал: {message.text}")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
