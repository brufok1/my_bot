import asyncio
import os
from aiogram import Bot, Dispatcher, F, types  # 1. Добавили F для ловли текста кнопок
from aiogram.filters import Command
from aiogram.types import KeyboardButton, ReplyKeyboardMarkup  # 2. Инструменты для кнопок

TOKEN = os.getenv("BOT_TOKEN")

bot = Bot(token=TOKEN)
dp = Dispatcher()

# 3. Создаем саму клавиатуру с двумя кнопками в один ряд
main_keyboard = ReplyKeyboardMarkup(
    keyboard=[[
        KeyboardButton(text="ℹ️ О боте"),
        KeyboardButton(text="👋 Поздороваться"),
    ]],
    resize_keyboard=True,  # Делает кнопки аккуратными и компактными по высоте
)


@dp.message(Command("start"))
async def cmd_start(message: types.Message):
  # Прикрепляем клавиатуру к приветственному сообщению через reply_markup
  await message.answer(
      "Привет! Я запущен на хостинге Bothost. Выбери действие на кнопках ниже:",
      reply_markup=main_keyboard,
  )


@dp.message(Command("info"))
async def cmd_info(message: types.Message):
  await message.answer("Это мой первый бот, пока что в разработке.")


# 4. Ловим нажатие на кнопку "ℹ️ О боте"
@dp.message(F.text == "ℹ️ О боте")
async def button_info(message: types.Message):
  await message.answer("Это мой первый бот, пока что в разработке.")


# 5. Ловим нажатие на кнопку "👋 Поздороваться" (с обращением по имени!)
@dp.message(F.text == "👋 Поздороваться")
async def button_hello(message: types.Message):
  await message.answer(
      f"Приятно познакомиться, {message.from_user.first_name}!"
  )


@dp.message()
async def echo_message(message: types.Message):
  if message.text:
    await message.answer(f"Ты написал: {message.text}")


async def main():
  await dp.start_polling(bot)


if __name__ == "__main__":
  asyncio.run(main())
