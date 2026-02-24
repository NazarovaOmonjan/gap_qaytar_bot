import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message

# 🔑 Впиши сюда свой токен от BotFather
BOT_TOKEN = "8283763086:AAFCt5Lzpq2IUn3bGSn1hOPhfHgjvPQVkGo"

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

# ====== ГРУППОВЫЕ СООБЩЕНИЯ ======
@dp.message(F.new_chat_members)
async def new_member_handler(message: Message):
    # Удаляем сообщение "X присоединился к группе"
    await message.delete()

@dp.message(F.left_chat_member)
async def left_member_handler(message: Message):
    # Удаляем сообщение "X вышел из группы"
    await message.delete()

# Если хочешь — можно добавить фильтр, чтобы бот ничего больше не делал
@dp.message()
async def block_all_other(message: Message):
    pass  # просто игнорирует остальные сообщения

# ====== ЗАПУСК ======
async def main():
    print("Бот запущен ✅")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())