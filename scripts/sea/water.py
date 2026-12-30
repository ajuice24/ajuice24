"""The colour of the ocean at any depth, for each time of day in Malé."""
from .draw import mix

WATERLINE = 190

# Pixels below the waterline -> colour.
DEPTHS = [0, 120, 330, 700, 1300, 2000, 2800]

MOODS = {
    "dawn": dict(
        name="Sunrise", sky=["#8fb7d9", "#f7c3b0", "#ffe6c2"], sun="#fff3d6", glow="#ffd9a8", land="#5d7f8f",
        water=["#8fdcd2", "#3fb0b8", "#1b7a9c", "#0f5480", "#0a3764", "#072248", "#04122e"], rays=.34),
    "day": dict(
        name="Daytime", sky=["#4fb8ec", "#9fe0f5", "#e6faf4"], sun="#ffffff", glow="#fff7c9", land="#3f8f88",
        water=["#6ce8dc", "#1fbcc9", "#0b8ab2", "#0a5f94", "#083f73", "#062751", "#041331"], rays=.42),
    "dusk": dict(
        name="Sunset", sky=["#3b2a6b", "#d9577a", "#ffb765"], sun="#ffe2a6", glow="#ff9a5c", land="#3d2352",
        water=["#f59a7a", "#b3587f", "#663f86", "#36317a", "#1b2560", "#0d1945", "#060f2c"], rays=.30),
    "night": dict(
        name="Night", sky=["#050a24", "#0d1f4d", "#1f4377"], sun="#f3f6ff", glow="#8fb8ff", land="#0a1a3a",
        water=["#1f6a8c", "#144f7c", "#0e3a69", "#0a2a55", "#081f45", "#061736", "#040e27"], rays=.16),
}


def mood_at(hour):
    """Light in Malé by local hour (sunrise and sunset barely move this close to the equator)."""
    if 5 <= hour < 7.5:
        return "dawn"
    if 7.5 <= hour < 17:
        return "day"
    if 17 <= hour < 19:
        return "dusk"
    return "night"


def colour(mood, y):
    """Water colour at page position y."""
    stops, d = MOODS[mood]["water"], max(y - WATERLINE, 0)
    for i in range(len(DEPTHS) - 1):
        if d <= DEPTHS[i + 1]:
            return mix(stops[i], stops[i + 1], (d - DEPTHS[i]) / (DEPTHS[i + 1] - DEPTHS[i]))
    return stops[-1]


def stops(mood, y0, y1, tint=None, amount=0):
    """Gradient stops for the slice y0..y1, so neighbouring slices meet exactly."""
    marks = sorted({y0, y1, *(WATERLINE + d for d in DEPTHS if y0 < WATERLINE + d < y1)})
    return [((m - y0) / (y1 - y0), mix(colour(mood, m), tint, amount) if tint else colour(mood, m)) for m in marks]
