from handlers import start, callback_handler
from aiogram import Dispatcher


def register_all_handlers(dp: Dispatcher):
    dp.include_router(start.router)
    dp.include_router(callback_handler.router)
