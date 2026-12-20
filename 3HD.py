import tkinter as tk
import math

root = tk.Tk()
root.title("ARTIN 3D WORLD")
root.geometry("800x600")

canvas = tk.Canvas(root, bg="black")
canvas.pack(fill="both", expand=True)

player_x = 0
player_y = 0
angle = 0

walls = [
    (100, 100, 200, 200),
    (-200, 150, -100, 250),
    (250, -200, 350, -100),
    (-300, -300, -200, -200)
]

keys = set()

def press(event):
    keys.add(event.keysym.lower())

def release(event):
    keys.discard(event.keysym.lower())

def draw():
    global player_x, player_y, angle

    speed = 5

    if "left" in keys:
        angle -= 0.06
    if "right" in keys:
        angle += 0.06
    if "w" in keys:
        player_x += math.sin(angle) * speed
        player_y += math.cos(angle) * speed
    if "s" in keys:
        player_x -= math.sin(angle) * speed
        player_y -= math.cos(angle) * speed
    if "a" in keys:
        player_x -= math.cos(angle) * speed
        player_y += math.sin(angle) * speed
    if "d" in keys:
        player_x += math.cos(angle) * speed
        player_y -= math.sin(angle) * speed

    canvas.delete("all")

    width = canvas.winfo_width()
    height = canvas.winfo_height()

    canvas.create_rectangle(
        0, 0, width, height // 2,
        fill="#101040", outline=""
    )

    canvas.create_rectangle(
        0, height // 2, width, height,
        fill="#303030", outline=""
    )

    for i in range(-10, 11):
        x = width // 2 + i * 50
        canvas.create_line(
            x, height // 2,
            width // 2 + i * 100, height,
            fill="#666666"
        )

    for i in range(1, 10):
        y = height // 2 + i * i * 5
        canvas.create_line(
            0, y, width, y,
            fill="#555555"
        )

    for wx, wy, x2, y2 in walls:
        dx = (wx + x2) / 2 - player_x
        dy = (wy + y2) / 2 - player_y

        distance = math.sqrt(dx*dx + dy*dy)

        direction = math.atan2(dx, dy) - angle

        while direction > math.pi:
            direction -= 2 * math.pi
        while direction < -math.pi:
            direction += 2 * math.pi

        if abs(direction) < 1.0 and distance > 1:
            screen_x = width / 2 + direction * 300
            size = min(300, 10000 / distance)

            canvas.create_rectangle(
                screen_x - size/2,
                height/2 - size/2,
                screen_x + size/2,
                height/2 + size/2,
                fill="#cc6633",
                outline="white"
            )

    canvas.create_text(
        100, 30,
        text="ARTIN 3D WORLD",
        fill="white",
        font=("Arial", 18, "bold")
    )

    canvas.create_text(
        110, 60,
        text="WASD: MOVE | ARROWS: TURN",
        fill="yellow",
        font=("Arial", 11)
    )

    root.after(30, draw)

root.bind("<KeyPress>", press)
root.bind("<KeyRelease>", release)

draw()
root.mainloop()

