from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from config import GAMES


def main_menu():
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="🎮 O‘ynash", callback_data="play"),
                InlineKeyboardButton(text="🏆 Reyting", callback_data="ranking")
            ],
            [
                InlineKeyboardButton(text="📊 Statistika", callback_data="stats"),
                InlineKeyboardButton(text="ℹ️ Bot haqida", callback_data="about")
            ]
        ]
    )
    return keyboard


def game_menu():
    buttons = []
    row = []
    for i, (name, emoji) in enumerate(GAMES.items(), start=1):
        row.append(InlineKeyboardButton(text=f"{emoji} {name}", callback_data=f"game_{name}"))
        if i % 2 == 0:
            buttons.append(row)
            row = []
    if row:
        buttons.append(row)
    buttons.append([InlineKeyboardButton(text="⬅️ Orqaga", callback_data="back")])
    keyboard = InlineKeyboardMarkup(inline_keyboard=buttons)
    return keyboard


from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

def ranking_keyboard(page: int, total_pages: int):
    # Prev / Next tugmalarini row sifatida tayyorlaymiz
    nav_buttons = []
    if page > 1:
        nav_buttons.append(InlineKeyboardButton(
            text="⬅️ Prev", callback_data=f"ranking_page_{page-1}"
        ))
    if page < total_pages:
        nav_buttons.append(InlineKeyboardButton(
            text="Next ➡️", callback_data=f"ranking_page_{page+1}"
        ))

    # Keyboardni inline_keyboard list shaklida yaratish
    inline_keyboard = []
    if nav_buttons:  # faqat tugma mavjud bo‘lsa qo‘shamiz
        inline_keyboard.append(nav_buttons)

    # Orqaga asosiy menu tugmasi alohida row
    inline_keyboard.append([
        InlineKeyboardButton(text="🏠 Asosiy menu", callback_data="main_menu")
    ])

    return InlineKeyboardMarkup(inline_keyboard=inline_keyboard)
