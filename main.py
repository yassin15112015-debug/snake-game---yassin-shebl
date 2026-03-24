import turtle
import time
import random
import winsound

# الإعدادات الأساسية
delay = 0.1
score = 0
high_score = 0
level = 1

# 1. إعداد الشاشة
win = turtle.Screen()
win.title(f"Snake Game: Level {level} - Yassin Programmer")
win.bgcolor("#121212")  # أسود عميق
win.setup(width=600, height=600)
win.tracer(0)

# 2. رأس الثعبان
head = turtle.Turtle()
head.shape("square")
head.color("#00FF00")  # أخضر نيون
head.penup()
head.goto(0, 0)
head.direction = "stop"

# 3. الطعام (الهدية)
food = turtle.Turtle()
food.shape("circle")
food.color("#FFD700")  # ذهبي
food.penup()
food.goto(0, 100)

# 4. لوحة المعلومات (Score & Level)
pen = turtle.Turtle()
pen.speed(0)
pen.color("white")
pen.penup()
pen.hideturtle()
pen.goto(0, 250)


def update_pen():
    pen.clear()
    pen.write(f"Level: {level}  Score: {score}  High: {high_score}",
              align="center", font=("Courier", 16, "bold"))


update_pen()

segments = []
obstacles = []

# وظيفة إنشاء الحواجز بشكل عشوائي حسب المستوى


def create_obstacles(num):
    for obs in obstacles:
        obs.goto(1000, 1000)  # إخفاء القديم
    obstacles.clear()
    for _ in range(num):
        obs = turtle.Turtle()
        obs.shape("square")
        obs.color("#FF4500")  # برتقالي ناري للحواجز
        obs.penup()
        obs.goto(random.randint(-200, 200), random.randint(-200, 200))
        obstacles.append(obs)


create_obstacles(3)  # نبدأ بـ 3 حواجز

# وظيفة الصوت


def play_sound(f, d):
    try:
        winsound.Beep(f, d)
    except:
        pass

# التحكم


def go_up():
    if head.direction != "down":
        head.direction = "up"


def go_down():
    if head.direction != "up":
        head.direction = "down"


def go_left():
    if head.direction != "right":
        head.direction = "left"


def go_right():
    if head.direction != "left":
        head.direction = "right"


win.listen()
win.onkeypress(go_up, "Up")
win.onkeypress(go_down, "Down")
win.onkeypress(go_left, "Left")
win.onkeypress(go_right, "Right")


def reset_game():
    global score, delay, level
    play_sound(150, 400)
    time.sleep(0.5)
    head.goto(0, 0)
    head.direction = "stop"
    for seg in segments:
        seg.goto(1000, 1000)
    segments.clear()
    score = 0
    level = 1
    delay = 0.1
    create_obstacles(3)
    update_pen()


def move():
    if head.direction == "up":
        head.sety(head.ycor() + 20)
    if head.direction == "down":
        head.sety(head.ycor() - 20)
    if head.direction == "left":
        head.setx(head.xcor() - 20)
    if head.direction == "right":
        head.setx(head.xcor() + 20)


# الحلقة الرئيسية
while True:
    win.update()

    # تصادم الحائط أو الحواجز
    if head.xcor() > 290 or head.xcor() < -290 or head.ycor() > 290 or head.ycor() < -290:
        reset_game()
    for obs in obstacles:
        if head.distance(obs) < 20:
            reset_game()

    # أكل الطعام
    if head.distance(food) < 20:
        play_sound(1000, 40)
        food.goto(random.randint(-270, 270), random.randint(-270, 270))

        new_segment = turtle.Turtle()
        new_segment.shape("square")
        # تغيير لون الجسم بناءً على عدد الأجزاء (تدرج ألوان)
        new_segment.color("#008000")
        new_segment.penup()
        segments.append(new_segment)

        score += 10
        if score % 50 == 0:  # كل 50 نقطة نزيد المستوى
            level += 1
            delay *= 0.9  # زيادة السرعة
            create_obstacles(3 + level)  # زيادة الحواجز
            play_sound(1500, 100)  # صوت تميز المستوى

        if score > high_score:
            high_score = score
        update_pen()

    # تحريك الجسم
    for i in range(len(segments)-1, 0, -1):
        segments[i].goto(segments[i-1].xcor(), segments[i-1].ycor())
    if len(segments) > 0:
        segments[0].goto(head.xcor(), head.ycor())

    move()

    # تصادم الجسم
    for segment in segments:
        if segment.distance(head) < 20:
            reset_game()

    time.sleep(delay)
