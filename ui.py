"""User interaction: keyboard, mouse, right-click menu and on-screen text."""
import sys
from OpenGL.GL import *
from OpenGL.GLUT import *
import config
import state
from utils.shapes import rect

MENU_TIMES = {1: ("Sunrise", 6.0), 2: ("Noon", 12.0), 3: ("Sunset", 18.0), 4: ("Midnight", 0.0)}
HELP = [
    "SPACE: pause   +/-: time speed   D/N: day/night",
    "LEFT/RIGHT: boat direction   UP/DOWN: boat speed",
    "Click sky: toggle day/night   Click river: steer boat",
    "Right click: menu   H: hide help   ESC: exit",
]


def _quit():
    try:
        glutLeaveMainLoop()
    except Exception:
        sys.exit(0)


def _toggle_day_night():
    state.time_of_day = 22.0 if 6 <= state.time_of_day < 18 else 10.0


def keyboard(key, x, y):
    if key == b' ':
        state.paused = not state.paused
    elif key in (b'+', b'='):
        state.time_speed = min(0.1, state.time_speed * 1.5)
    elif key in (b'-', b'_'):
        state.time_speed = max(0.001, state.time_speed / 1.5)
    elif key in (b'd', b'D'):
        state.time_of_day = 10.0
    elif key in (b'n', b'N'):
        state.time_of_day = 22.0
    elif key in (b'h', b'H'):
        state.show_help = not state.show_help
    elif key == b'\x1b':
        _quit()


def special_keys(key, x, y):
    if key == GLUT_KEY_LEFT:
        state.boat_dir = -1
    elif key == GLUT_KEY_RIGHT:
        state.boat_dir = 1
    elif key == GLUT_KEY_UP:
        state.boat_speed = min(3.0, state.boat_speed + 0.3)
    elif key == GLUT_KEY_DOWN:
        state.boat_speed = max(0.2, state.boat_speed - 0.3)


def mouse(button, button_state, x, y):
    if button != GLUT_LEFT_BUTTON or button_state != GLUT_DOWN:
        return
    # window coords start top-left; our ortho coords start bottom-left
    wx = x * config.WIDTH / glutGet(GLUT_WINDOW_WIDTH)
    wy = config.HEIGHT - y * config.HEIGHT / glutGet(GLUT_WINDOW_HEIGHT)
    if wy > config.HORIZON_Y:
        _toggle_day_night()
    elif config.NILE_BOTTOM < wy < config.NILE_TOP:
        state.boat_dir = 1 if wx > state.boat_x else -1


def _menu(value):
    if value in MENU_TIMES:
        state.time_of_day = MENU_TIMES[value][1]
    elif value == 5:
        state.paused = not state.paused
    elif value == 9:
        _quit()
    return 0


def create_menu():
    glutCreateMenu(_menu)
    for value, (label, _) in MENU_TIMES.items():
        glutAddMenuEntry(label.encode(), value)
    glutAddMenuEntry(b"Pause / Resume", 5)
    glutAddMenuEntry(b"Exit", 9)
    glutAttachMenu(GLUT_RIGHT_BUTTON)


def draw_text(x, y, text, font=GLUT_BITMAP_HELVETICA_12):
    glRasterPos2f(x, y)
    for ch in text:
        glutBitmapCharacter(font, ord(ch))


def draw_hud():
    t = state.time_of_day
    hh, mm = int(t), int((t - int(t)) * 60)
    label = f"Time {hh:02d}:{mm:02d}" + ("   [PAUSED]" if state.paused else "")

    glColor4f(0, 0, 0, 0.45)                   # translucent panel behind text
    panel_h = 40 + (len(HELP) * 18 if state.show_help else 0)
    rect(5, config.HEIGHT - panel_h - 5, 380, panel_h)

    glColor3f(1, 1, 1)
    draw_text(15, config.HEIGHT - 30, label, GLUT_BITMAP_HELVETICA_18)
    if state.show_help:
        for i, h in enumerate(HELP):
            draw_text(15, config.HEIGHT - 55 - i * 18, h)
