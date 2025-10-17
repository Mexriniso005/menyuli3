from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
import asyncio

# 🔐 Bot tokeningiz
BOT_TOKEN = "8313533095:AAEPq2AA8fHCVV9nRm5UjUJ3ELjczpk-5uY"

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

# 🌍 Asosiy menyu (sayohat yo‘nalishlari)
def main_menu():
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="🇪🇺 Yevropa", url="https://www.youtube.com/@EuropeTravelVlog"),
            InlineKeyboardButton(text="🇦🇸 Osiyo", url="https://www.youtube.com/@AsiaAdventureTV")
        ],
        [
            InlineKeyboardButton(text="🌍 Afrika", url="https://www.youtube.com/@AfricaExplorer"),
            InlineKeyboardButton(text="🇺🇿 O‘zbekiston", url="https://t.me/s/uztravel_guide")
        ],
        [
            InlineKeyboardButton(text="✈️ Sayohat turlari", url="https://t.me/s/travel_tours_uz"),
            InlineKeyboardButton(text="💡 Foydali maslahatlar", url="https://www.youtube.com/@TravelTipsUz")
        ],
        [
            InlineKeyboardButton(text="⚙️ Sozlamalar", callback_data="sozlamalar")
        ]
    ])

# 🔙 Orqaga tugmasi
def back_button():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="⬅️ Orqaga", callback_data="back_to_menu")]
    ])

# 🚀 /start buyrug‘i
@dp.message(Command("start"))
async def start_cmd(message: types.Message):
    await message.answer(
        "🌍 Salom, *TravelYo‘ldosh* botiga xush kelibsiz! ✈️\n\n"
        "Siz uchun eng go‘zal joylar, sarguzashtlar va foydali sayohat maslahatlarini jamladik 🌅\n\n"
        "Quyidagi yo‘nalishlardan birini tanlang 👇",
        reply_markup=main_menu(),
        parse_mode="Markdown"
    )

# ⚙️ Sozlamalar oynasi
@dp.callback_query(lambda c: c.data == "sozlamalar")
async def sozlamalar(callback: types.CallbackQuery):
    await callback.message.edit_text(
        "⚙️ **Sozlamalar**\n\n"
        "Bu yerda siz:\n"
        "• Tilni o‘zgartirishingiz 🌐\n"
        "• Tungi rejimni yoqishingiz 🌙\n"
        "• Bildirishnomalarni boshqarishingiz 🔔 mumkin.",
        reply_markup=back_button(),
        parse_mode="Markdown"
    )
    await callback.answer()

# 🔙 Asosiy menyuga qaytish
@dp.callback_query(lambda c: c.data == "back_to_menu")
async def back_to_menu(callback: types.CallbackQuery):
    await callback.message.edit_text(
        "🏠 *Asosiy menyu:*\n\nQuyidagi sayohat yo‘nalishlaridan birini tanlang 👇",
        reply_markup=main_menu(),
        parse_mode="Markdown"
    )
    await callback.answer()

# 🏁 Botni ishga tushirish
async def main():
    print("✅ TravelYo‘ldosh bot ishga tushdi!")
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
