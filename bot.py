import asyncio
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import CommandStart
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

TOKEN = "8840023655:AAFlZpSJBKgFsc8suPU7_yDikTv2q4QfHLo"

bot = Bot(token=TOKEN)
dp = Dispatcher()

language_keyboard = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text="🇺🇿 O'zbekcha", callback_data="lang_uz"),
            InlineKeyboardButton(text="🇷🇺 Русский", callback_data="lang_ru"),
        ],
        [
            InlineKeyboardButton(text="🇬🇧 English", callback_data="lang_en")
        ]
    ]
)

@dp.message(CommandStart())
async def start_cmd(message: types.Message):
    await message.answer(
        "Xush kelibsiz! Iltimos, tilni tanlang:\n\n"
        "Добро пожаловать! Пожалуйста, выберите язык:\n\n"
        "Welcome! Please select a language:",
        reply_markup=language_keyboard
    )

@dp.callback_query(F.data.startswith("lang_"))
async def process_language(callback: types.CallbackQuery):
    lang = callback.data.split("_")[1]
    
    if lang == "uz":
        text = "Siz O'zbek tilini tanladingiz. Servisga xush kelibsiz!"
    elif lang == "ru":
        text = "Вы выбрали русский язык. Добро пожаловать в сервис!"
    else:
        text = "You selected English. Welcome to the service!"
        
    await callback.message.edit_text(text)
    await callback.answer()

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
