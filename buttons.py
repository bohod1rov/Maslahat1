from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


menu = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="📚 O‘qish", callback_data="study"),InlineKeyboardButton(text="💰 Pul ishlash", callback_data="money")],
        [InlineKeyboardButton(text="💪 Motivatsiya", callback_data="motivation"),InlineKeyboardButton(text="🧠 Fokus", callback_data="focus")]
])

orqa= InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="⬅️ Orqaga", callback_data="back")]
])