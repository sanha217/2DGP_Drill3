import pico2d
import math

# --- 설정 상수 ---
# 애니메이션의 주요 속성을 상수로 정의합니다.
SPEED = 10
BUMPER = 50
CANVAS_WIDTH = 800
CANVAS_HEIGHT = 600

# --- pico2d 초기화 및 리소스 로딩 ---
pico2d.open_canvas(CANVAS_WIDTH, CANVAS_HEIGHT)
character = pico2d.load_image('character.png')


def draw_character(x, y):
    """
    화면을 지우고 캐릭터를 새로운 위치에 그린 후, 잠시 딜레이를 줍니다.
    원본 코드의 draw_boy 함수와 동일한 기능을 합니다.
    """
    pico2d.clear_canvas_now()
    character.draw_now(x, y)
    pico2d.delay(0.1)


# --- 기본 이동 함수 ---

def move_horizontally(y_pos, start_x, end_x):
    """캐릭터를 지정된 y축 위치에서 수평으로 이동시킵니다."""
    step = SPEED if start_x < end_x else -SPEED
    for x in range(start_x, end_x, step):
        draw_character(x, y_pos)


def move_vertically(x_pos, start_y, end_y):
    """캐릭터를 지정된 x축 위치에서 수직으로 이동시킵니다."""
    step = SPEED if start_y < end_y else -SPEED
    for y in range(start_y, end_y, step):
        draw_character(x_pos, y)


def move_diagonally(start_pos, end_pos):
    """두 지점 사이를 대각선으로 부드럽게 이동시킵니다."""
    start_x, start_y = start_pos
    end_x, end_y = end_pos

    distance = math.sqrt((end_x - start_x)**2 + (end_y - start_y)**2)
    if distance == 0:
        return

    num_steps = int(distance / SPEED)
    if num_steps == 0:
        return

    dx = (end_x - start_x) / num_steps
    dy = (end_y - start_y) / num_steps

    current_x, current_y = start_x, start_y
    for _ in range(num_steps):
        current_x += dx
        current_y += dy
        draw_character(current_x, current_y)


# --- 패턴 그리기 함수 ---

def run_rectangle_pattern():
    """캐릭터가 사각형 경로를 따라 움직이도록 합니다."""
    print("사각형 패턴 실행")
    start_x = 400

    # 1. 아래쪽 가장자리 (왼쪽 -> 오른쪽)
    move_horizontally(BUMPER, start_x, CANVAS_WIDTH - BUMPER)
    # 2. 오른쪽 가장자리 (아래 -> 위)
    move_vertically(CANVAS_WIDTH - BUMPER, BUMPER, CANVAS_HEIGHT - BUMPER)
    # 3. 위쪽 가장자리 (오른쪽 -> 왼쪽)
    move_horizontally(CANVAS_HEIGHT - BUMPER, CANVAS_WIDTH - BUMPER, BUMPER)
    # 4. 왼쪽 가장자리 (위 -> 아래)
    move_vertically(BUMPER, CANVAS_HEIGHT - BUMPER, BUMPER)
    # 5. 시작 지점으로 복귀
    move_horizontally(BUMPER, BUMPER, start_x)


def run_triangle_pattern():
    """캐릭터가 삼각형 경로를 따라 움직이도록 합니다."""
    print("삼각형 패턴 실행")
    start_x = 400

    # 1. 삼각형의 밑변
    move_horizontally(BUMPER, start_x, CANVAS_WIDTH - BUMPER * 2)
    # 2. 첫 번째 대각선
    p1 = (CANVAS_WIDTH - BUMPER * 2, BUMPER)
    p2 = (400, CANVAS_HEIGHT - BUMPER)
    move_diagonally(p1, p2)
    # 3. 두 번째 대각선
    p3 = (BUMPER * 2, BUMPER)
    move_diagonally(p2, p3)
    # 4. 시작 지점으로 복귀
    move_horizontally(BUMPER, BUMPER * 2, start_x)


def run_circle_pattern():
    """캐릭터가 원 경로를 따라 움직이도록 합니다."""
    print("원 패턴 실행")
    center_x, center_y = 400, 300
    radius = 250

    # 원본 코드의 로직을 그대로 유지: 360도부터 0도 방향으로 회전하며, 270도 오프셋을 적용합니다.
    # 이는 원의 가장 아래쪽(270도)에서 시작하여 시계 방향으로 한 바퀴 도는 움직임입니다.
    for deg in range(360, 0, -SPEED):
        angle_in_rad = math.radians(deg + 270)
        x = center_x + radius * math.cos(angle_in_rad)
        y = center_y + radius * math.sin(angle_in_rad)
        draw_character(x, y)


# --- 메인 실행 로직 ---
if __name__ == '__main__':
    try:
        while True:
            run_rectangle_pattern()
            run_triangle_pattern()
            run_circle_pattern()
    finally:
        # 프로그램이 어떤 이유로든 종료될 때 캔버스를 닫아줍니다.
        pico2d.close_canvas()