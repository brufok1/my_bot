import asyncio
import os
from aiogram import Bot, Dispatcher, F, types
from aiogram.filters import Command
from aiogram.types import (
    InlineKeyboardButton,  # 1. Новые инструменты для Inline-кнопок
    InlineKeyboardMarkup,
    KeyboardButton,
    ReplyKeyboardMarkup,
)

TOKEN = os.getenv("BOT_TOKEN")

bot = Bot(token=TOKEN)
dp = Dispatcher()

# Нижняя клавиатура (добавили третью кнопку "📋 Меню")
main_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="ℹ️ О боте"),
            KeyboardButton(text="👋 Поздороваться"),
        ],
        [KeyboardButton(text="📋 Меню")],
    ],
    resize_keyboard=True,
)

# 2. Создаем Inline-клавиатуру (кнопки внутри сообщения)
inline_menu = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(
                text="🎁 Показать секрет", callback_data="secret_btn"
            )
        ],
        [
            InlineKeyboardButton(
                text="🌐 Мой GitHub", url="https://github.com"
            )
        ],
    ]
)

@dp.message(Command("start"))
async def cmd_start(message: types.Message):
  await message.answer(
      "Привет! Я запущен на хостинге Bothost. Выбери действие на кнопках ниже:",
      reply_markup=main_keyboard,
  )

@dp.message(Command("info"))
async def cmd_info(message: types.Message):
  await message.answer("Это мой первый бот, пока что в разработке.")

@dp.message(F.text == "ℹ️ О боте")
async def button_info(message: types.Message):
  await message.answer("Это мой первый бот, пока что в разработке.")

@dp.message(F.text == "👋 Поздороваться")
async def button_hello(message: types.Message):
  await message.answer(
      f"Приятно познакомиться, {message.from_user.first_name}!"
  )

# 3. Отправляем сообщение с прикрепленными Inline-кнопками
@dp.message(F.text == "📋 Меню")
async def show_inline_menu(message: types.Message):
  await message.answer(
      "Вот интерактивное меню прямо в сообщении:", reply_markup=inline_menu
  )

# 4. Ловим нажатие на Inline-кнопку по её скрытому коду callback_data
@dp.callback_query(F.data == "secret_btn")
async def handle_secret_button(callback: types.CallbackQuery):
  # Меняем текст исходного сообщения прямо на месте
  await callback.message.edit_text(
      "🎉 Секрет открыт! Ты научился редактировать сообщения через Inline-кнопки."
  )
  # Обязательно говорим Telegram, что нажатие обработано (убирает "часики" на кнопке)
  await callback.answer()

@dp.message()
async def echo_message(message: types.Message):
  if message.text:
    await message.answer(f"Ты написал: {message.text}")

async def main():
  await dp.start_polling(bot)

if __name__ == "__main__":
  asyncio.run(main())
