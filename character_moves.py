from pico2d import *
import math

open_canvas()

boy = load_image('character.png')

bumper = 50
speed = 10
height = get_canvas_height()
width = get_canvas_width()

def draw_boy(x, y):
    clear_canvas_now()
    boy.draw_now(x, y)
    delay(0.1)


def move_top(start, end):
    print('Move Top')

    sign = 1 if start < end else -1
    for x in range(start, end, sign * speed):
        draw_boy(x, height - bumper)

def move_left(start, end):
    print('Move Left')

    sign = 1 if start < end else -1
    for y in range(start, end, sign * speed):
        draw_boy(0 + bumper, y)


def move_bottom(start, end):
    print('Move bottom')

    sign = 1 if start < end else -1
    for x in range(start, end, sign * speed):
        draw_boy(x, 0 + bumper)


def move_right(start, end):
    print('Move Right')

    sign = 1 if start < end else -1
    for y in range(start, end, sign * speed):
        draw_boy(width - bumper, y)


def move_rectangle():
    print('Move Rectangle')
    start_x = 400
    move_bottom(start_x, width - bumper)
    move_right(0 + bumper, height - bumper)
    move_top(width - bumper, 0 + bumper)
    move_left(height - bumper, 0 + bumper)
    move_bottom(0 + bumper, start_x)

def move_triangle():
    print('Move Triangle')
    draw_boy(400, 300)

def move_circle():
    print('Move Circle')
    r = 250
    for deg in range(360, 0, -speed):
        deg += 270
        x = r * math.cos(math.radians(deg)) + 400
        y = r * math.sin(math.radians(deg)) + 300
        draw_boy(x, y)

while True:
    move_rectangle()
    # move_triangle()
    move_circle()
    break

close_canvas()
