"""Timer function: updates the state every frame (~60 FPS)."""
import math
from OpenGL.GLUT import *
import config
import state
from objects import sky, camel


def update(value):
    if not state.paused:
        state.time_of_day = (state.time_of_day + state.time_speed) % 24

        state.boat_x += state.boat_speed * state.boat_dir
        if state.boat_x > config.WIDTH - 90:
            state.boat_dir = -1
        elif state.boat_x < 90:
            state.boat_dir = 1

        state.caravan_x += 0.6
        if state.caravan_x - 2 * camel.SPACING > config.WIDTH + 60:
            state.caravan_x = -80

        state.walk_phase += 0.12
        state.wave_phase += 0.05
        state.cloud_offset += 0.3

    sky.update_brightness()
    glutPostRedisplay()                        # ask GLUT to call display() again
    glutTimerFunc(config.TIMER_MS, update, 0)  # schedule the next frame
