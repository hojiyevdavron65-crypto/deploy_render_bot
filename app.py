import asyncio
import logging
from loader import bot,dp
from aiogram import Router
from handlers import setup_handlers
from middlewares.throtling import ThrottlingMiddleware


async def main()->None:

    main_router=setup_handlers()
    dp.include_router(main_router)
    logging.info("bot ishlamoqda...")
    await dp.start_polling(bot)

    #Antispam uchun
    dp.message.middleware(ThrottlingMiddleware(slow_mode_delay=3))




if __name__=="__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())


