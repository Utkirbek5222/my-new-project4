import psycopg2
import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

API_TOKEN = "7261511602:AAEMEu3A3F-n3m5dFhl0nRfuTAO9ZTVvpPk"

bot = Bot(token=API_TOKEN)
dp = Dispatcher()

conn = psycopg2.connect(
    dbname="mydb",
    user="postgres",
    password="12345678",
    host="localhost",
    port="5432"
)
cursor = conn.cursor()

main_kb = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="Products")]
    ],
    resize_keyboard=True
)


@dp.message(Command("start"))
async def start_cmd(message: types.Message):
    # Faqat tugma chiqadi
    await message.answer("Quyidagi tugmadan foydalaning", reply_markup=main_kb)


@dp.message(lambda message: message.text == "Products")
async def get_products(message: types.Message):
    cursor.execute("SELECT name, price FROM core_product;")
    rows = cursor.fetchall()

    if not rows:
        await message.answer("Hozircha mahsulot yo‘q.")
    else:
        text = "\n".join([f"{name} — {price} so'm" for name, price in rows])
        await message.answer(text)


async def main():
    print("Bot ishga tushdi...")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
