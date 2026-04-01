import tkinter as tk
from math import \
     sin, cos, sqrt, pi

root = tk.Tk()

canvas = tk.Canvas(
    root,
    width=1000,
    height=500
)

canvas.pack()

ball_mode = None
bat_mode = None

down_angle = pi / 2

bat_angle = down_angle
bat_speed = 0

def bat_coords():
    return (
        300, 250,
        300 + cos(bat_angle) * 200,
        250 + sin(bat_angle) * 200
    )

bat = canvas.create_line(
    *bat_coords(),
    width=20
)

ball_pitch_speed = 10
ball_speed_x = 0
ball_speed_y = 0

ball_start_x = 950
ball_start_y = 400

ball_x = ball_start_x
ball_y = ball_start_y

def ball_coords():
    return (
        ball_x - 5, ball_y - 5,
        ball_x + 5, ball_y + 5
    )

ball = canvas.create_oval(
    *ball_coords(),
    width=20
)

keys = set()

def keydown(e):
    keys.add(e.char)

root.bind("<KeyPress>", keydown)
    
def keyup(e):
    keys.remove(e.char)
            
root.bind("<KeyRelease>", keyup)

def frame():
    
    global ball_mode, bat_mode
    global bat_angle, bat_speed
    global ball_x, ball_y
    global ball_speed_x, ball_speed_y

    if ball_mode is None:
        if "p" in keys:
            ball_mode = "pitch"
            
    if ball_mode is not None:
        if ball_mode == "pitch":
            ball_x -= ball_pitch_speed
            if ball_x <= 0:
                ball_x = ball_start_x
                ball_y = ball_start_y
                ball_mode = None
        elif ball_mode == "fly":
            ball_x += ball_speed_x
            ball_y += ball_speed_y
            if ball_x >= 1000:
                ball_x = ball_start_x
                ball_y = ball_start_y
                ball_mode = None
                print("HIT WALL")
        canvas.coords(ball, *ball_coords())

    if bat_mode is None:
        if "a" in keys:
            bat_mode = "ready"
            
    if bat_mode is not None:
        if bat_mode == "ready":
            if "a" not in keys:
                bat_mode = "swing"
                bat_speed = (bat_angle ** 2) / 20
            else:
                bat_angle += 0.1
        if bat_mode == "swing":
            bat_angle -= bat_speed
            if bat_angle < 0:
                bat_mode = "return"
        if bat_mode == "return":
            bat_angle += 0.1
            if bat_angle > down_angle:
                bat_angle = down_angle
                bat_mode = None
        canvas.coords(bat, *bat_coords())

    dist1 = sqrt( ((300 + cos(bat_angle) * 100) - ball_x) ** 2 +
                 ((250 + sin(bat_angle) * 100) - ball_y) ** 2 )
    
    dist2 = abs(cos(bat_angle) * (250 - ball_y) -
               sin(bat_angle) * (300 - ball_x))

    if ball_mode == "pitch" and \
       dist1 <= 100 and \
       dist2 <= ball_pitch_speed * 1.5 + 20: # 20 aprox. thickness
        ball_mode = "fly"
        ball_angle = bat_angle - (pi / 2)
        ball_speed_x = cos(ball_angle) * (10 + bat_speed * (dist1 + 100))
        ball_speed_y = sin(ball_angle) * (10 + bat_speed * (dist1 + 100))
        print("hit bat")

    root.after(50, frame)

frame()
