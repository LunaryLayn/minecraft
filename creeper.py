from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *
import random

def color_cube(colorv):
    he = 0.5
    
    v1 = [-he, -he, he]
    v2 = [-he, he, he]
    v3 = [he, -he, he]
    v4 = [he, he, he]
    v5 = [he, -he, -he]
    v6 = [he, he, -he]
    v7 = [-he, he, -he]
    v8 = [-he, -he, -he]
    
    glColor3fv(colorv)
    
    glBegin(GL_POLYGON)
    glVertex3fv(v8)
    glVertex3fv(v7)
    glVertex3fv(v6)
    glVertex3fv(v5)
    glEnd()
    
    glBegin(GL_POLYGON)
    glVertex3fv(v1)
    glVertex3fv(v3)
    glVertex3fv(v4)
    glVertex3fv(v2)
    glEnd()
    
    glBegin(GL_POLYGON)
    glVertex3fv(v3)
    glVertex3fv(v5)
    glVertex3fv(v6)
    glVertex3fv(v4)
    glEnd()
    
    glBegin(GL_POLYGON)
    glVertex3fv(v1)
    glVertex3fv(v2)
    glVertex3fv(v7)
    glVertex3fv(v8)
    glEnd()
    
    glBegin(GL_POLYGON)
    glVertex3fv(v1)
    glVertex3fv(v3)
    glVertex3fv(v5)
    glVertex3fv(v8)
    glEnd()
    
    glBegin(GL_POLYGON)
    glVertex3fv(v2)
    glVertex3fv(v4)
    glVertex3fv(v6)
    glVertex3fv(v7)
    glEnd()

def cube_at(x, y, z, color):
    glPushMatrix()
    glTranslatef(x, y, z)

    if isinstance(color[0], list):
        c = random.choice(color)
    else:
        c = color

    color_cube(c)
    glPopMatrix()

def hollow_box(px, py, pz, ancho, alto, largo, color):
    for x in range(ancho):
        for y in range(alto):
            for z in range(largo):
                if (
                    x == 0 or x == ancho - 1 or
                    y == 0 or y == alto - 1 or
                    z == 0 or z == largo - 1
                ):
                    cube_at(px + x, py + y, pz + z, color)

def draw_creeper():
    verdes = [
        [0.2, 0.8, 0.2],
        [0.15, 0.7, 0.15],
        [0.25, 0.9, 0.25]
    ]

    hollow_box(0, 18, 0, 8, 8, 8, verdes)
    hollow_box(2, 6, 0, 4, 12, 8, verdes)
    hollow_box(-1, 0, 0, 4, 6, 8, verdes)
    hollow_box(5, 0, 0, 4, 6, 8, verdes)

    draw_face()

def draw_face():
    negro = [0, 0, 0]
    x = -1

    cube_at(x, 23, 2, negro)
    cube_at(x, 23, 1, negro)
    cube_at(x, 23, 5, negro)
    cube_at(x, 23, 6, negro)
    cube_at(x, 22, 2, negro)
    cube_at(x, 22, 1, negro)
    cube_at(x, 22, 5, negro)
    cube_at(x, 22, 6, negro)

    cube_at(x, 21, 3, negro)
    cube_at(x, 21, 4, negro)

    cube_at(x, 20, 2, negro)
    cube_at(x, 20, 3, negro)
    cube_at(x, 20, 4, negro)
    cube_at(x, 20, 5, negro)

    cube_at(x, 19, 3, negro)
    cube_at(x, 19, 4, negro)
    cube_at(x, 19, 5, negro)
    cube_at(x, 19, 2, negro)

    cube_at(x, 18, 2, negro)
    cube_at(x, 18, 5, negro)

def display():
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

    w = glutGet(GLUT_WINDOW_WIDTH)
    h = glutGet(GLUT_WINDOW_HEIGHT)

    if h == 0:
        h = 1

    cx = 4.0
    cy = 12.5
    cz = 4.0

    glViewport(0, h // 2, w // 2, h // 2)

    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluPerspective(45, (w / 2) / (h / 2), 1, 300)

    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()
    gluLookAt(-35, 30, 35,
              cx, cy, cz,
              0, 1, 0)

    draw_creeper()

    glViewport(w // 2, h // 2, w // 2, h // 2)

    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()
    gluLookAt(-40, cy, cz,
              0, cy, cz,
              0, 1, 0)

    draw_creeper()

    glViewport(0, 0, w // 2, h // 2)

    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()
    gluLookAt(cx, cy, -40,
              cx, cy, 0,
              0, 1, 0)

    draw_creeper()

    glViewport(w // 2, 0, w // 2, h // 2)

    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()
    gluLookAt(-28, 55, 28,
              cx, cy, cz,
              0, 1, 0)

    draw_creeper()

    glutSwapBuffers()

def init():
    glClearColor(0.9, 0.9, 0.9, 1.0)
    glEnable(GL_DEPTH_TEST)

def reshape(w, h):
    if h == 0:
        h = 1
    glViewport(0, 0, w, h)

def main():
    glutInit()
    glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB | GLUT_DEPTH)
    glutInitWindowSize(800, 600)
    glutInitWindowPosition(100, 100)
    glutCreateWindow(b" CREEPER ACTIVIDAD 1")

    init()

    glutDisplayFunc(display)
    glutReshapeFunc(reshape)

    glutMainLoop()

if __name__ == "__main__":
    main()