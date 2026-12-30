"""What hangs in the sky, by local hour in Malé."""
MOODS = ("dawn", "day", "dusk", "night")


def mood_at(hour):
    if 5 <= hour < 7.5:
        return "dawn"
    if 7.5 <= hour < 17:
        return "day"
    if 17 <= hour < 19:
        return "dusk"
    return "night"
