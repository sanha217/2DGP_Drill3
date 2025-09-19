# 2024184023 이산하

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


def move_diagonal(start, end):
    start_x = start[0]
    start_y = start[1]
    end_x = end[0]
    end_y = end[1]

    distance = math.sqrt((end_x - start_x) ** 2 + (end_y - start_y) ** 2)
    step = distance / speed
    step = int(step)

    dx = (end_x - start_x) / step
    dy = (end_y - start_y) / step

    for i in range(step):
        start_x += dx
        start_y += dy
        draw_boy(start_x, start_y)

def move_triangle():
    print('Move Triangle')
    start_x = 400
    move_bottom(start_x, width - bumper * 2)
    move_diagonal((width - bumper * 2, 0 + bumper), (400, height - bumper))
    move_diagonal((400, height - bumper), (0 + bumper * 2, 0 + bumper))
    move_bottom(0 + bumper * 2, start_x)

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
    move_triangle()
    move_circle()

close_canvas()
