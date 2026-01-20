import asyncio
from aiogram.enums.chat_action import ChatAction
from aiogram.enums.dice_emoji import DiceEmoji
from keyboards.buttons import game_menu


async def play_game(message, emoji, multiplier=10):
    dice_msg = await message.answer_dice(emoji=emoji)
    await asyncio.sleep(2)

    value = dice_msg.dice.value

    # Score logikasi
    if value <= 6:
        score = value * multiplier
    else:
        score = value  # o‘zi
    if value == 6:
        special_msg = "🤩 Jackpot!"
    elif value == 1:
        special_msg = "😅 Afsus!"
    else:
        special_msg = ""

    # Natija matni
    result_message = (
        f"🎮 Siz o‘yinda roll qilidingiz: <b>{value}</b>\n"
        f"⭐ Sizning ochkoingiz: <b>{score}</b>\n"
        f"{special_msg}"
    )

    result = {
        "value": value,
        "score": score,
        "message": result_message
    }

    await message.answer(result["message"], parse_mode="HTML")
    await message.chat.do(ChatAction.TYPING)
    await asyncio.sleep(2.5)
    await message.answer("Yana o'ynaysizmi 🙂", reply_markup=game_menu())

    return result


async def play_dice(message):
    return await play_game(message, DiceEmoji.DICE)


async def play_dart(message):
    return await play_game(message, DiceEmoji.DART)


async def play_basketball(message):
    return await play_game(message, DiceEmoji.BASKETBALL)


async def play_football(message):
    return await play_game(message, DiceEmoji.FOOTBALL)


async def play_slot(message):
    # slotda ko‘pincha koeffitsiyent balandroq bo‘ladi
    return await play_game(message, DiceEmoji.SLOT_MACHINE, multiplier=20)


async def play_bowling(message):
    return await play_game(message, DiceEmoji.BOWLING)


GAME_HANDLERS = {
    "DICE": play_dice,
    "DART": play_dart,
    "BASKETBALL": play_basketball,
    "FOOTBALL": play_football,
    "SLOT_MACHINE": play_slot,
    "BOWLING": play_bowling,
}
