def format_ranking_page(users: dict, current_user_id: int, page: int = 1, per_page: int = 10):
    ranking = sorted(users.items(), key=lambda x: x[1]["stats"]["score"], reverse=True)
    total_pages = (len(ranking) - 1) // per_page + 1

    start = (page - 1) * per_page
    end = start + per_page
    page_ranking = ranking[start:end]

    text = f"🏆 <b>TOP REYTING</b> (Page {page}/{total_pages})\n\n"

    medals = ["🥇", "🥈", "🥉"]

    for i, (user_id, user) in enumerate(page_ranking, start=start):
        medal = medals[i] if i < 3 else f"{i+1}."
        username = f"@{user['username']}" if user["username"] else user["fullname"]
        text += (
            f"{medal} {username}\n"
            f"   ⭐ Ochko: {user['stats']['score']}\n"
            f"   🎮 O‘yinlar: {user['stats']['total_games']}\n\n"
        )

    # Current user o‘rnini ko‘rsatish
    for idx, (user_id, user) in enumerate(ranking):
        if int(user_id) == current_user_id:
            text += (
                "━━━━━━━━━━━━━━\n"
                "👤 <b>Sizning o‘rningiz</b>\n"
                f"📍 O‘rin: {idx + 1}\n"
                f"⭐ Ochko: {user['stats']['score']}\n"
                f"🎮 O‘yinlar: {user['stats']['total_games']}"
            )
            break

    return text, total_pages
