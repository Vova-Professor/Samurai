import asyncio
from aiogram import Bot, Dispatcher
import os
from sql import init_db
from handlers.admin import router as admin_commands
from handlers.check import router as check
from handlers.regular import router as regular
from handlers.config import router as config
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv('BOT_TOKEN')

async def main():
    if not TOKEN:
        raise ValueError("No Token Provided... Check if you have already set one in the enviroment variables.")
    bot = Bot(token=TOKEN)
    dp = Dispatcher()

    dp.include_routers(
        check,
        admin_commands,
        regular,
        config
    )
    await init_db()
    await dp.start_polling(bot)


if __name__ == '__main__':
    asyncio.run(main())