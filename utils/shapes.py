"""Reusable drawing helpers built on the OpenGL primitives."""
import math
from OpenGL.GL import *
import state


def set_color(rgb, lit=True):
    """Set current color. 'lit' objects get darker at night."""
    k = state.brightness if lit else 1.0
    glColor3f(rgb[0] * k, rgb[1] * k, rgb[2] * k)


def lerp(a, b, t):
    """Linear interpolation between two numbers (t from 0 to 1)."""
    return a + (b - a) * t


def lerp_color(c1, c2, t):
    """Color interpolation: mixes two colors."""
    return (lerp(c1[0], c2[0], t), lerp(c1[1], c2[1], t), lerp(c1[2], c2[2], t))


def rect(x, y, w, h):
    glBegin(GL_QUADS)
    glVertex2f(x, y)
    glVertex2f(x + w, y)
    glVertex2f(x + w, y + h)
    glVertex2f(x, y + h)
    glEnd()


def gradient_rect(x, y, w, h, bottom_color, top_color, lit=True):
    """Quad with a different color at the bottom and top -> smooth shading."""
    glBegin(GL_QUADS)
    set_color(bottom_color, lit)
    glVertex2f(x, y)
    glVertex2f(x + w, y)
    set_color(top_color, lit)
    glVertex2f(x + w, y + h)
    glVertex2f(x, y + h)
    glEnd()


def triangle(p1, p2, p3):
    glBegin(GL_TRIANGLES)
    glVertex2f(*p1)
    glVertex2f(*p2)
    glVertex2f(*p3)
    glEnd()


def polygon(points):
    glBegin(GL_POLYGON)
    for p in points:
        glVertex2f(*p)
    glEnd()


def circle(cx, cy, r, segments=40):
    glBegin(GL_TRIANGLE_FAN)
    glVertex2f(cx, cy)
    for i in range(segments + 1):
        a = 2 * math.pi * i / segments
        glVertex2f(cx + r * math.cos(a), cy + r * math.sin(a))
    glEnd()


def ellipse(cx, cy, rx, ry):
    """An ellipse is a unit circle after scaling."""
    glPushMatrix()
    glTranslatef(cx, cy, 0)
    glScalef(rx, ry, 1)
    circle(0, 0, 1)
    glPopMatrix()


def line(x1, y1, x2, y2, width=1.0):
    glLineWidth(width)
    glBegin(GL_LINES)
    glVertex2f(x1, y1)
    glVertex2f(x2, y2)
    glEnd()
