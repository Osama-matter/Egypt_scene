"""The Nile river with animated waves, and the near river bank."""
import math
from OpenGL.GL import *
import config
import state
from utils.shapes import set_color, gradient_rect, rect, line


def draw_river():
    gradient_rect(0, config.NILE_BOTTOM, config.WIDTH,
                  config.NILE_TOP - config.NILE_BOTTOM,
                  config.WATER_BOTTOM, config.WATER_TOP)
    set_color((0.75, 0.88, 1.0))
    glLineWidth(1.5)
    for row in range(4):
        y0 = config.NILE_BOTTOM + 20 + row * 30
        glBegin(GL_LINE_STRIP)                 # sine wave
        for x in range(0, config.WIDTH + 1, 10):
            glVertex2f(x, y0 + 3 * math.sin(x * 0.03 + state.wave_phase * 2 + row))
        glEnd()


def draw_near_bank():
    set_color(config.GRASS)
    rect(0, 0, config.WIDTH, config.NILE_BOTTOM)
    set_color((0.20, 0.45, 0.15))
    for x in range(10, config.WIDTH, 25):      # reeds moving with the wind
        lean = 4 * math.sin(state.wave_phase + x)
        line(x, config.NILE_BOTTOM - 5, x + lean, config.NILE_BOTTOM + 18, 2)
