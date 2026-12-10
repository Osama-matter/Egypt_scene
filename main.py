"""Entry point: creates the window, sets up projection and registers callbacks."""
from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *
import config
import animation
import ui
from objects import sky, landscape, nile, boat, camel


def init():
    glClearColor(0, 0, 0, 1)
    glShadeModel(GL_SMOOTH)
    glEnable(GL_BLEND)
    glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)
    glEnable(GL_POINT_SMOOTH)
    glEnable(GL_LINE_SMOOTH)

    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluOrtho2D(0, config.WIDTH, 0, config.HEIGHT)   # 2D orthographic projection

    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()


def display():
    glClear(GL_COLOR_BUFFER_BIT)
    glLoadIdentity()

    # Draw back to front (painter's order)
    sky.draw_sky()
    sky.draw_stars()
    sky.draw_sun()
    sky.draw_moon()
    sky.draw_clouds()
    landscape.draw_ground()
    landscape.draw_pyramids()
    camel.draw_caravan()
    landscape.draw_palms()
    nile.draw_river()
    boat.draw_boat()
    nile.draw_near_bank()
    ui.draw_hud()

    glutSwapBuffers()                          # double buffering


def reshape(w, h):
    glViewport(0, 0, w, h)


def main():
    glutInit()
    glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGBA)
    glutInitWindowSize(config.WIDTH, config.HEIGHT)
    glutInitWindowPosition(100, 50)
    glutCreateWindow(config.TITLE)

    init()
    ui.create_menu()

    glutDisplayFunc(display)
    glutReshapeFunc(reshape)
    glutKeyboardFunc(ui.keyboard)
    glutSpecialFunc(ui.special_keys)
    glutMouseFunc(ui.mouse)
    glutTimerFunc(config.TIMER_MS, animation.update, 0)

    glutMainLoop()


if __name__ == "__main__":
    main()
