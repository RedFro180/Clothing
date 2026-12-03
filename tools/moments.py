# Moment-drop sketches (docs/viral-growth.md §3): ready captions for dated moments, drawn in the shop's
# stencil style. Numbers 301+ (separate from the 01-219 catalog). Run: python3 tools/moments.py
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import svgs_dark as sd
import svgs_set3  # noqa: F401  (registers the extra icons)
from designs_data import D

MOMENTS = [
    D("here-lies-your-resolution", ["HERE LIES", "YOUR RESOLUTION."], "JAN 1 – JAN 8", "tombstone", "front",
      "Quitters Day, Fri 8 Jan 2027. Ad risk L.", "moment", args={"label": "RIP", "hand": False}),
    D("one-hour-closer", ["ONE HOUR CLOSER.", "THANKS, CLOCKS."], "", "clock", "front",
      "Daylight saving starts Sun 14 Mar 2027. Ad risk L.", "moment", args={"h": 2, "m": 0}),
    D("clock-still-ticking", ["STILL TRAINING.", "THE CLOCK'S STILL TICKING."], "", "reaper_glass", "back",
      "Doomsday Clock reset (late Jan 2027, date TBA). No names or marks. Ad risk L.", "moment"),
    D("rock-incoming", ["ROCK INCOMING.", "LEG DAY STAYS."], "", "rot_lifter", "front",
      "Any asteroid-odds headline (no victims). Ad risk L.", "moment"),
    D("paid-one-of-the-two", ["PAID ONE", "OF THE TWO TODAY."], "", "tombstone", "front",
      "Tax Day, Thu 15 Apr 2027 ('death and taxes' proverb). Ad risk L.", "moment", args={"label": "TAXES", "hand": False}),
    D("worms-clock-in-early", ["LONGEST NIGHT OF THE YEAR.", "THE WORMS CLOCK IN EARLY."], "", "moon", "back",
      "Winter solstice, 21 Dec. Ad risk L.", "moment"),
]

if __name__ == "__main__":
    out = os.path.normpath(os.path.join(os.path.dirname(__file__), "..", "designs", "moments"))
    os.makedirs(out, exist_ok=True)
    for i, d in enumerate(MOMENTS):
        print(sd.render(301 + i, d, out=out))
