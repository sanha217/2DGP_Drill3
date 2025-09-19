from pico2d import *
import math

open_canvas()

boy = load_image('character.png')

def draw_boy(x, y):
    clear_canvas_now()
    boy.draw_now(x, y)
    delay(0.1)
    pass


def move_rectangle():
    print('Move Rectangle')
    draw_boy(400, 300)
    pass

def move_triangle():
    print('Move Triangle')
    draw_boy(400, 300)
    pass

def move_circle():
    print('Move Circle')
    r = 200
    for deg in range(0, 360):
        x = r * math.cos(math.radians(deg)) + 400
        y = r * math.sin(math.radians(deg)) + 300
        draw_boy(x, y)
    pass

while True:
    # move_rectangle()
    # move_triangle()
    move_circle()
    pass

close_canvas()
