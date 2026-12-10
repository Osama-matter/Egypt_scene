"""Camel caravan - hierarchical model: body -> legs (upper -> lower), body -> neck -> head."""
import math
from OpenGL.GL import *
import config
import state
from utils.shapes import set_color, rect, ellipse, polygon, circle, line

SPACING = 140


def _leg(swing, knee, color):
    """Upper leg rotates at the hip, lower leg rotates at the knee."""
    set_color(color)
    glPushMatrix()
    glRotatef(swing, 0, 0, 1)
    rect(-4, -26, 8, 26)                       # upper leg
    glTranslatef(0, -26, 0)
    glRotatef(knee, 0, 0, 1)
    rect(-3, -24, 6, 24)                       # lower leg
    rect(-5, -27, 10, 4)                       # foot
    glPopMatrix()


def _legs(phase, near):
    color = config.CAMEL if near else config.CAMEL_DARK
    offset = 0 if near else math.pi            # far legs move opposite
    for hip_x, extra in ((28, 0), (-28, math.pi)):
        p = phase + offset + extra
        glPushMatrix()
        glTranslatef(hip_x, -8, 0)
        _leg(20 * math.sin(p), -15 * abs(math.sin(p)), color)
        glPopMatrix()


def _camel(phase):
    _legs(phase, near=False)

    set_color(config.CAMEL)
    ellipse(0, 0, 45, 20)                      # body
    ellipse(-2, 18, 20, 16)                    # hump
    set_color((0.75, 0.15, 0.15))
    polygon([(-20, 14), (16, 14), (12, 24), (-16, 24)])   # saddle blanket
    set_color(config.CAMEL_DARK)
    line(-44, 4, -52, -18, 2)                  # tail

    glPushMatrix()                             # neck (child of body)
    glTranslatef(38, 5, 0)
    glRotatef(-35 + 5 * math.sin(phase * 2), 0, 0, 1)
    set_color(config.CAMEL)
    rect(-6, 0, 12, 42)
    glPushMatrix()                             # head (child of neck)
    glTranslatef(0, 42, 0)
    glRotatef(40, 0, 0, 1)
    ellipse(8, 2, 15, 8)
    set_color((0.1, 0.1, 0.1))
    circle(10, 5, 1.8)                         # eye
    glPopMatrix()
    glPopMatrix()

    _legs(phase, near=True)


def draw_caravan():
    for i in range(3):
        s = 0.7 if i == 2 else 1.0             # last one is a baby camel
        glPushMatrix()
        glTranslatef(state.caravan_x - i * SPACING, config.CARAVAN_Y - 61 * (1 - s), 0)
        glScalef(s, s, 1)
        _camel(state.walk_phase + i * 1.2)
        glPopMatrix()
