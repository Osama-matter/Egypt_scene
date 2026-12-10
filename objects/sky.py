"""Sky gradient, sun, moon, stars and clouds + day/night brightness."""
import math
import random
from OpenGL.GL import *
import config
import state
from utils.shapes import set_color, lerp_color, gradient_rect, circle, line

# (hour, top color, bottom color) -> the sky color is interpolated between them
SKY_KEYS = [
    (0.0,  (0.02, 0.02, 0.10), (0.05, 0.05, 0.20)),
    (5.0,  (0.05, 0.05, 0.25), (0.20, 0.15, 0.35)),
    (6.5,  (0.35, 0.45, 0.75), (0.98, 0.60, 0.35)),
    (9.0,  (0.30, 0.60, 0.95), (0.70, 0.85, 1.00)),
    (16.0, (0.30, 0.60, 0.95), (0.70, 0.85, 1.00)),
    (18.0, (0.40, 0.30, 0.60), (0.98, 0.50, 0.25)),
    (19.5, (0.05, 0.05, 0.25), (0.25, 0.15, 0.35)),
    (24.0, (0.02, 0.02, 0.10), (0.05, 0.05, 0.20)),
]

random.seed(7)
STARS = [(random.uniform(0, config.WIDTH),
          random.uniform(config.HORIZON_Y + 20, config.HEIGHT),
          random.uniform(0, 6.28)) for _ in range(80)]

CLOUDS = [(100, 520, 1.0), (450, 470, 0.7), (750, 540, 1.2)]   # (x, y, scale)


def sky_colors():
    t = state.time_of_day
    for i in range(len(SKY_KEYS) - 1):
        h1, top1, bot1 = SKY_KEYS[i]
        h2, top2, bot2 = SKY_KEYS[i + 1]
        if h1 <= t <= h2:
            k = (t - h1) / (h2 - h1)
            return lerp_color(top1, top2, k), lerp_color(bot1, bot2, k)
    return SKY_KEYS[0][1], SKY_KEYS[0][2]


def update_brightness():
    """How bright the scene is, based on sun height."""
    t = state.time_of_day
    if 6 <= t <= 18:
        height = math.sin((t - 6) / 12 * math.pi)
        state.brightness = 0.45 + 0.55 * min(1.0, height * 1.5)
    else:
        state.brightness = 0.45


def _arc_position(progress):
    """progress 0..1 across the sky -> (x, y) on a half ellipse."""
    a = progress * math.pi
    x = config.WIDTH / 2 - (config.WIDTH / 2 - 50) * math.cos(a)
    y = config.HORIZON_Y - 40 + 300 * math.sin(a)
    return x, y


def draw_sky():
    top, bottom = sky_colors()
    gradient_rect(0, config.HORIZON_Y, config.WIDTH,
                  config.HEIGHT - config.HORIZON_Y, bottom, top, lit=False)


def draw_sun():
    t = state.time_of_day
    if not (5.5 <= t <= 18.5):
        return
    progress = (t - 5.5) / 13
    x, y = _arc_position(progress)
    height = math.sin(progress * math.pi)
    color = lerp_color((1.0, 0.45, 0.1), (1.0, 0.95, 0.3), height)  # orange -> yellow

    glPushMatrix()
    glTranslatef(x, y, 0)
    glRotatef(state.wave_phase * 20, 0, 0, 1)      # rays spin
    set_color(color, lit=False)
    for i in range(12):
        a = math.radians(i * 30)
        line(45 * math.cos(a), 45 * math.sin(a), 60 * math.cos(a), 60 * math.sin(a), 3)
    circle(0, 0, 38)
    glPopMatrix()


def draw_moon():
    t = state.time_of_day
    if 5.5 < t < 18.5:
        return
    progress = ((t - 18.5) % 24) / 11
    x, y = _arc_position(progress)
    glPushMatrix()
    glTranslatef(x, y, 0)
    set_color((0.95, 0.95, 0.85), lit=False)
    circle(0, 0, 28)
    set_color((0.80, 0.80, 0.72), lit=False)      # craters
    circle(-8, 6, 6)
    circle(9, -5, 4)
    circle(3, 12, 3)
    glPopMatrix()


def draw_stars():
    t = state.time_of_day
    if 5.5 < t < 19:
        return
    set_color((1, 1, 1), lit=False)
    for x, y, phase in STARS:
        glPointSize(1.5 + 1.5 * (math.sin(phase + state.wave_phase * 3) + 1) / 2)  # twinkle
        glBegin(GL_POINTS)
        glVertex2f(x, y)
        glEnd()


def _cloud():
    circle(0, 0, 25)
    circle(25, 10, 30)
    circle(55, 0, 25)
    circle(28, -8, 22)


def draw_clouds():
    span = config.WIDTH + 300
    for x, y, s in CLOUDS:
        cx = (x + state.cloud_offset * s) % span - 150
        glPushMatrix()
        glTranslatef(cx, y, 0)
        glScalef(s, s * 0.8, 1)
        set_color((1, 1, 1))
        _cloud()
        glPopMatrix()
