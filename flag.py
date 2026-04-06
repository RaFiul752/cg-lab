import turtle

t = turtle.Turtle()
t.speed(3)

# 🟩 Green Rectangle (Flag background)
t.penup()
t.goto(-200, 100)
t.pendown()
t.color("green")
t.begin_fill()
for i in range(2):
    t.forward(400)  # width
    t.right(90)
    t.forward(200)  # height
    t.right(90)
t.end_fill()

# 🔴 Red Circle (Sun) – correct position
# Bangladesh flag এ circle flag height এবং width অনুযায়ী slightly left
circle_center_x = -200 + 400 * 0.5 - 10  # horizontal center slightly left
circle_center_y = 100 - 200 * 0.5        # vertical center
t.penup()
t.goto(circle_center_x, circle_center_y - 60)  # circle draw start
t.pendown()
t.color("red")
t.begin_fill()
t.circle(60)
t.end_fill()

t.hideturtle()
turtle.done()