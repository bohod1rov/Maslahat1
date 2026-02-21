import asyncio
from os import getenv
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiogram.types import Message, CallbackQuery

from buttons import menu,orqa

load_dotenv()
TOKEN = getenv("BOT_TOKEN")

dp = Dispatcher()


@dp.message(Command("start"))
async def command_start_handler(message: Message):
    await message.answer(f"Assalomu Aleykum {message.from_user.full_name}!\n""Bo‘limni tanlang 👇",reply_markup=menu)


@dp.callback_query()
async def menu_handler(clbk:CallbackQuery):
    if clbk.data == "study":
        await clbk.message.edit_text("📚 O‘qish maslahati:\n\n""Har kuni kamida 30 daqiqa kitob o‘qing 📖",reply_markup=orqa)

    elif clbk.data == "money":
        await clbk.message.edit_text("💰 Pul ishlash g‘oyasi:\n\n""Freelance platformalarda ro‘yxatdan o‘ting va xizmat taklif qiling 💻",reply_markup=orqa)

    elif clbk.data == "motivation":
        await clbk.message.edit_text("💪 Motivatsiya:\n\n""Bugun qilsang – ertaga natija ko‘rasan 🔥",reply_markup=orqa)

    elif clbk.data == "focus":
        await clbk.message.edit_text("🧠 Fokus maslahati:\n\n""25 daqiqa ishlang, 5 daqiqa dam oling ⏳",reply_markup=orqa)

    elif clbk.data =="back":
        await clbk.message.edit_text("Bo‘limni tanlang 👇",reply_markup=menu)
    await clbk.answer()


async def main():
    bot = Bot(token=TOKEN)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())