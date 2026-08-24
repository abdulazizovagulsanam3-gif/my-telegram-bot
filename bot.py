botimport asyncio
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import CommandStart
from aiogram.types import LabeledPrice, PreCheckoutQuery, InlineKeyboardMarkup, InlineKeyboardButton

TOKEN = "8842678833:AAHykXcxabTT58o9pE0fGjnQs8_GBSucBwg"
CHANNEL_USERNAME = "@crenxz"

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(CommandStart())
async def start_cmd(message: types.Message):
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="⭐ 10 Stars билан сотиб олиш", callback_data="buy_photos")]
    ])
    
    await message.answer(
        f"Салом, {message.from_user.first_name}!\n\n"
        f"✨ **{CHANNEL_USERNAME}** каналининг эксклюзив тўплами!\n"
        "Бу ерда Чонгукнинг (Jungkook) энг сўнгги 4K (3:4) форматидаги расмлар тўпламини олишинг мумкин.\n\n"
        "Пакет нархи: **10 Telegram Stars**",
        reply_markup=keyboard,
        parse_mode="Markdown"
    )

@dp.callback_query(F.data == "buy_photos")
async def send_invoice(callback: types.CallbackQuery):
    await callback.answer()
    prices = [LabeledPrice(label="Jungkook 4K Photo Pack", amount=10)]
    
    await bot.send_invoice(
        chat_id=callback.from_user.id,
        title="Jungkook Exclusive 4K Photos",
        description=f"Чонгукнинг энг янги 4K форматидаги расмлар тўплами ({CHANNEL_USERNAME}).",
        payload="jungkook_photos_payload",
        provider_token="",
        currency="XTR",
        prices=prices
    )

@dp.pre_checkout_query()
async def process_pre_checkout(pre_checkout_query: PreCheckoutQuery):
    await bot.answer_pre_checkout_query(pre_checkout_query.id, ok=True)

@dp.message(F.successful_payment)
async def successful_payment(message: types.Message):
    await message.answer("🎉 Тўлов муваффақиятли амалга оширилди! Расмларни юклаб олишингиз мумкин.")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
