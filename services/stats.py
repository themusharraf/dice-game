def format_user_stats(user):
    stats = user["stats"]
    hourly = user["hourly"]
    weekly = user["weekly"]

    text = (
        "<b>📊 Sizning statistikangiz</b>\n\n"

        "<b>👤 Foydalanuvchi</b>\n"
        f"Ism: {user['fullname']}\n"
        f"Username: @{user['username']}\n"
        f"Ro‘yxatdan o‘tgan: {user['registered_at']}\n\n"

        "<b>🎮 O‘yinlar</b>\n"
        f"Jami o‘yinlar: {stats['total_games']}\n"
        f"Yutuqlar: {stats['wins']}\n"
        f"Yutqazishlar: {stats['losses']}\n"
        f"Umumiy ochko: {stats['score']}\n\n"

        "<b>⏱ Soatlik</b>\n"
        f"Ochko: {hourly['score']}\n"
        f"Oxirgi reset: {hourly['last_reset']}\n\n"

        "<b>📅 Haftalik</b>\n"
        f"Ochko: {weekly['score']}\n"
        f"Oxirgi reset: {weekly['last_reset']}"
    )
    return text
