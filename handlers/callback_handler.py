from aiogram import Router
from config import DATA_FILE
from games.dice import GAME_HANDLERS
from aiogram.types import CallbackQuery
from utils.file_handler import read_json
from services.stats import format_user_stats
from aiogram.enums.chat_action import ChatAction
from services.ranking import format_ranking_page
from services.user_manager import update_user_score
from keyboards.buttons import main_menu, game_menu, ranking_keyboard

router = Router()


@router.callback_query()
async def callbacks(call: CallbackQuery):
    data = call.data

    if data == "play":
        await call.message.edit_text("O'yin tanlang:", reply_markup=game_menu())

    elif data.startswith("game_"):
        game_name = data.split("_", 1)[1]
        game_func = GAME_HANDLERS.get(game_name)
        if not game_func:
            await call.answer("Noma’lum o‘yin", show_alert=True)
            return
        result = await game_func(call.message)
        await update_user_score(call.from_user.id, result["score"])
        await call.message.edit_text(
            result["message"], reply_markup=main_menu())

    elif data == "stats":
        await call.message.chat.do(ChatAction.TYPING)
        users = await read_json(DATA_FILE)
        user = users.get(str(call.from_user.id))

        if not user:
            await call.answer("Statistika topilmadi", show_alert=True)
            return

        await call.message.edit_text(
            format_user_stats(user),
            reply_markup=main_menu(),
            parse_mode="HTML"
        )

    elif data == "ranking":
        await call.message.chat.do(ChatAction.TYPING)
        users = await read_json(DATA_FILE)
        text, total_pages = format_ranking_page(users, call.from_user.id, page=1)
        keyboard = ranking_keyboard(1, total_pages)

        await call.message.edit_text(
            text,
            reply_markup=keyboard,
            parse_mode="HTML"
        )

    elif data.startswith("ranking_page_"):
        await call.message.chat.do(ChatAction.TYPING)
        page = int(data.split("_")[-1])
        users = await read_json(DATA_FILE)

        text, total_pages = format_ranking_page(users, call.from_user.id, page)
        keyboard = ranking_keyboard(page, total_pages)

        await call.message.edit_text(
            text,
            reply_markup=keyboard,
            parse_mode="HTML"
        )


    elif data == "main_menu":
        await call.message.chat.do(ChatAction.TYPING)
        await call.message.edit_text("Asosiy menyu:", reply_markup=main_menu())

    elif data == "back":
        await call.message.chat.do(ChatAction.TYPING)
        await call.message.edit_text("Asosiy menyu:", reply_markup=main_menu())

    elif data == "about":
        await call.message.chat.do(ChatAction.TYPING)
        await call.message.edit_text(
            "Dice Game Bot — real vaqt o'yin, soatlik va haftalik reyting, o'rta yoshdagilar uchun qulay UI.",
            reply_markup=main_menu()
        )
