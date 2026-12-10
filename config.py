"""Global settings: window size, scene layout and color palette."""

WIDTH = 1000
HEIGHT = 600
TITLE = b"Egyptian Scene - Day & Night on the Nile"
TIMER_MS = 16          # ~60 frames per second

# Scene layout (y values in pixels, bottom = 0)
HORIZON_Y = 300        # sky starts here
NILE_TOP = 170         # desert ends / river starts
NILE_BOTTOM = 40       # river ends / near river bank starts
CARAVAN_Y = 240        # y of the camel body center
BOAT_Y = 105           # y of the boat bottom

# Colors (r, g, b)
SAND_LIGHT = (0.93, 0.80, 0.55)
SAND_DARK = (0.80, 0.62, 0.38)
PYRAMID_LIT = (0.90, 0.75, 0.45)
PYRAMID_SHADE = (0.68, 0.52, 0.30)
WATER_TOP = (0.20, 0.50, 0.75)
WATER_BOTTOM = (0.08, 0.28, 0.50)
GRASS = (0.25, 0.55, 0.20)
CAMEL = (0.75, 0.55, 0.32)
CAMEL_DARK = (0.58, 0.40, 0.22)
WOOD = (0.50, 0.32, 0.15)
WOOD_DARK = (0.33, 0.20, 0.08)
SAIL = (0.97, 0.95, 0.88)
PALM_TRUNK = (0.45, 0.30, 0.15)
PALM_LEAF = (0.15, 0.50, 0.15)
