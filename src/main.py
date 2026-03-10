from __future__ import annotations

import asyncio
import logging

from aiogram import Bot, Dispatcher

from .config import get_bot_token
from .handlers import router


async def main() -> None:
    logging.basicConfig(level=logging.INFO)

    bot = Bot(token=get_bot_token())
    dp = Dispatcher()
    dp.include_router(router)

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())

