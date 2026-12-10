"""Desert ground, pyramids and palm trees."""
import math
from OpenGL.GL import *
import config
import state
from utils.shapes import set_color, gradient_rect, triangle, polygon, circle, line

PYRAMIDS = [(220, 120, 110), (430, 170, 160), (620, 90, 80)]   # (center x, half width, height)
PALMS = [(60, 1.0), (150, 0.8), (880, 1.1), (955, 0.85)]       # (x, scale)
LEAF_ANGLES = [-25, 15, 55, 90, 125, 165, 205]


def draw_ground():
    gradient_rect(0, config.NILE_TOP, config.WIDTH,
                  config.HORIZON_Y - config.NILE_TOP,
                  config.SAND_DARK, config.SAND_LIGHT)


def _pyramid(cx, half, h):
    base = config.HORIZON_Y - 25
    apex = (cx, base + h)
    split = cx + half * 0.25          # where the lit face meets the shaded face
    set_color(config.PYRAMID_LIT)
    triangle((cx - half, base), (split, base), apex)
    set_color(config.PYRAMID_SHADE)
    triangle((split, base), (cx + half, base), apex)
    # stone rows on the lit face
    for i in range(1, 6):
        f = i / 6
        y = base + h * f
        line(cx - half * (1 - f), y, cx + half * 0.25 * (1 - f), y, 1)


def draw_pyramids():
    for cx, half, h in PYRAMIDS:
        _pyramid(cx, half, h)


def _palm(sway):
    set_color(config.PALM_TRUNK)
    polygon([(-6, 0), (6, 0), (4, 85), (-2, 85)])
    set_color((0.35, 0.22, 0.10))
    for y in range(10, 85, 12):           # trunk rings
        line(-5, y, 5, y - 3, 1.5)

    # crown = child of the trunk; leaves = children of the crown
    glPushMatrix()
    glTranslatef(1, 85, 0)
    glRotatef(sway, 0, 0, 1)
    set_color(config.PALM_LEAF)
    for a in LEAF_ANGLES:
        glPushMatrix()
        glRotatef(a, 0, 0, 1)
        triangle((0, 3), (0, -3), (50, -10))
        glPopMatrix()
    set_color((0.45, 0.28, 0.10))
    circle(-4, -4, 4)
    circle(4, -5, 4)
    glPopMatrix()


def draw_palms():
    for x, s in PALMS:
        glPushMatrix()
        glTranslatef(x, config.NILE_TOP - 5, 0)
        glScalef(s, s, 1)
        _palm(6 * math.sin(state.wave_phase + x))
        glPopMatrix()
