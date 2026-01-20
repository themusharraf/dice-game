from aiogram import Router
from aiogram.types import Message
from keyboards.buttons import main_menu
from aiogram.filters import CommandStart
from services.user_manager import register_user
from aiogram.enums.chat_action import ChatAction

router = Router()


@router.message(CommandStart)
async def cmd_start(message: Message):
    await message.chat.do(ChatAction.TYPING)
    await register_user(message.from_user.id, message.from_user.full_name, message.from_user.username)
    await message.answer(f"Salom {message.from_user.full_name}! Botga xush kelibsiz!", reply_markup=main_menu())
