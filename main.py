import asyncio
import os
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, WebAppInfo

BOT_TOKEN = os.getenv("BOT_TOKEN")

keyboard = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(
            text="PS EXAM",
            web_app=WebAppInfo(url="https://bobojonabdurahmonov.github.io/psexam/")
        )]
    ]
)

aboutkey = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="Admin", url="https://t.me/becoderr")]
    ]
)

async def start_handler(msg: types.Message):
    await msg.answer(
        "Welcome to our Pro Spelling Exam bot. "
        "You can enhance your words spelling and numbers spelling skills with it.\n\n"
        "For start, just click this button👇",
        reply_markup=keyboard
    )

async def calladmin(msg: types.Message):
    await msg.answer(
        "You can send some feedback and support to owner👇",
        reply_markup=aboutkey
    )

async def main():
    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()

    dp.message.register(start_handler, Command("start"))
    dp.message.register(calladmin, Command("calladmin"))

    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
