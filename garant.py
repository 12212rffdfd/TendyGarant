import os
import asyncio
from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiogram.types import Message

TOKEN = os.getenv("BOT_TOKEN")

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def start(message: Message):
    await message.answer(
        "🛡 Добро пожаловать в TendyGarant!\n\n"
        "/create — создать сделку\n"
        "/deals — мои сделки\n"
        "/check — проверить статус\n"
        "/support — поддержка\n"
        "/rules — правила"
    )

@dp.message(Command("create"))
async def create(message: Message):
    await message.answer(
        "🤝 Создание сделки\n"
        "Пока это демонстрационный режим.\n"
        "Не отправляй деньги до проверки условий."
    )

@dp.message(Command("deals"))
async def deals(message: Message):
    await message.answer("📂 Пока у тебя нет сохранённых сделок.")

@dp.message(Command("check"))
async def check(message: Message):
    await message.answer("🔎 Напиши ID сделки для проверки.")

@dp.message(Command("support"))
async def support(message: Message):
    await message.answer("💬 Поддержка TendyGarant пока настраивается.")

@dp.message(Command("rules"))
async def rules(message: Message):
    await message.answer(
        "📜 Правила TendyGarant\n"
        "1. Проверяй условия сделки.\n"
        "2. Подтверждай каждый этап.\n"
        "3. Не передавай деньги неизвестным лицам.\n"
        "4. Бот пока не хранит и не переводит деньги."
    )

async def main():
    if not TOKEN:
        raise RuntimeError("Не задан BOT_TOKEN")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
