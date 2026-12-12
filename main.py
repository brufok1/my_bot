import asyncio
import os
from aiogram import Bot, Dispatcher, F, types
from aiogram.filters import Command
from aiogram.types import (
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    KeyboardButton,
    ReplyKeyboardMarkup,
)

TOKEN = os.getenv("BOT_TOKEN")

bot = Bot(token=TOKEN)
dp = Dispatcher()

# Хранилище очков: {ID_пользователя: количество_очков}
user_scores = {}

# Нижняя клавиатура
main_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="👋 Поздороваться")],
        [
            KeyboardButton(text="📋 Меню"),
            KeyboardButton(text="🎮 Кликер"),
        ],
    ],
    resize_keyboard=True,
)

# Inline-клавиатура для меню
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

# Inline-клавиатура для кликера
clicker_keyboard = InlineKeyboardMarkup(
    inline_keyboard=[[
        InlineKeyboardButton(text="➕ Кликнуть", callback_data="click_plus"),
        InlineKeyboardButton(text="🔄 Сбросить", callback_data="click_reset"),
    ]]
)


@dp.message(Command("start"))
async def cmd_start(message: types.Message):
  await message.answer(
      "Привет! Выбери действие на кнопках ниже:",
      reply_markup=main_keyboard,
  )


@dp.message(F.text == "👋 Поздороваться")
async def button_hello(message: types.Message):
  await message.answer(
      f"Приятно познакомиться, {message.from_user.first_name}!"
  )


@dp.message(F.text == "📋 Меню")
async def show_inline_menu(message: types.Message):
  await message.answer(
      "Вот интерактивное меню прямо в сообщении:",
      reply_markup=inline_menu,
  )


@dp.callback_query(F.data == "secret_btn")
async def handle_secret_button(callback: types.CallbackQuery):
  await callback.message.edit_text(
      "🎉 Секрет открыт! Ты научился редактировать сообщения через Inline-кнопки."
  )
  await callback.answer()


@dp.message(F.text == "🎮 Кликер")
async def open_clicker(message: types.Message):
  user_id = message.from_user.id
  score = user_scores.get(user_id, 0)

  await message.answer(
      f"🎮 Твой счет: {score}",
      reply_markup=clicker_keyboard,
  )


@dp.callback_query(F.data == "click_plus")
async def handle_click_plus(callback: types.CallbackQuery):
  user_id = callback.from_user.id
  new_score = user_scores.get(user_id, 0) + 1
  user_scores[user_id] = new_score

  await callback.message.edit_text(
      f"🎮 Твой счет: {new_score}",
      reply_markup=clicker_keyboard,
  )
  await callback.answer()


@dp.callback_query(F.data == "click_reset")
async def handle_click_reset(callback: types.CallbackQuery):
  user_id = callback.from_user.id
  user_scores[user_id] = 0

  await callback.message.edit_text(
      "🎮 Твой счет: 0",
      reply_markup=clicker_keyboard,
  )
  await callback.answer("Счет обнулен!")


async def main():
  await dp.start_polling(bot)


if __name__ == "__main__":
  asyncio.run(main())
