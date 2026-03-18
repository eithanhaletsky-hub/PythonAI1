LEVELS = [
    (0, "🌱 מתחיל"),
    (50, "📘 לומד"),
    (150, "📗 מתקדם"),
    (300, "⭐ מקצוען"),
    (600, "🔥 מומחה"),
    (1000, "🏆 מאסטר")
]

def get_level(xp):
    current = LEVELS[0][1]
    for required_xp, name in LEVELS:
        if xp >= required_xp:
            current = name
        else:
            break
    return current


def get_next_level_xp(xp):
    for required_xp, _ in LEVELS:
        if xp < required_xp:
            return required_xp
    return None
