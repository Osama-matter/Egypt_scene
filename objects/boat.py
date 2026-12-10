"""Felucca boat - hierarchical model: hull -> mast -> sail, hull -> oar."""
import math
from OpenGL.GL import *
import config
import state
from utils.shapes import set_color, polygon, rect, triangle, line


def _hull():
    set_color(config.WOOD)
    polygon([(-55, 0), (55, 0), (80, 25), (-80, 25)])
    set_color((0.9, 0.8, 0.3))
    rect(-50, 8, 100, 4)                       # decorative stripe
    set_color(config.WOOD_DARK)
    line(-80, 25, 80, 25, 3)


def _mast():
    set_color(config.WOOD_DARK)
    rect(-3, 0, 6, 110)


def _sail():
    """Drawn relative to the top of the mast."""
    set_color(config.SAIL)
    triangle((35, 10), (-55, -88), (25, -88))
    set_color(config.WOOD_DARK)
    line(35, 10, -55, -88, 3)                  # the yard


def _oar():
    set_color(config.WOOD_DARK)
    rect(-2, -50, 4, 50)
    rect(-5, -62, 10, 14)                      # blade


def draw_boat():
    bob = 3 * math.sin(state.wave_phase * 2)
    tilt = 2 * math.sin(state.wave_phase * 2 + 1)

    glPushMatrix()                             # ---- boat (parent)
    glTranslatef(state.boat_x, config.BOAT_Y + bob, 0)
    glRotatef(tilt, 0, 0, 1)
    if state.boat_dir < 0:
        glScalef(-1, 1, 1)                     # mirror when moving left
    _hull()

    glPushMatrix()                             # ---- mast (child of hull)
    glTranslatef(10, 25, 0)
    _mast()
    glPushMatrix()                             # ---- sail (child of mast)
    glTranslatef(0, 110, 0)
    glRotatef(5 * math.sin(state.wave_phase), 0, 0, 1)
    _sail()
    glPopMatrix()
    glPopMatrix()

    glPushMatrix()                             # ---- oar (child of hull)
    glTranslatef(-60, 22, 0)
    glRotatef(-30 + 20 * math.sin(state.wave_phase * 3), 0, 0, 1)
    _oar()
    glPopMatrix()

    glPopMatrix()
