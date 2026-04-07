from aiogram import Router, Dispatcher
from .users import user_router


def setup_handlers()->Router:
    main_router = Router()
    main_router.include_router(user_router)

    return main_router