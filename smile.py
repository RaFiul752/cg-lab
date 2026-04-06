import turtle

t = turtle.Turtle()
t.speed(3)

# 🟡 Face (circle)
t.penup()
t.goto(0, -100)
t.pendown()
t.pensize(3)
t.color("black", "yellow")
t.begin_fill()
t.circle(100)
t.end_fill()

# 👁️ Left Eye
t.penup()
t.goto(-35, 40)
t.pendown()
t.color("black")
t.begin_fill()
t.circle(10)
t.end_fill()

# 👁️ Right Eye
t.penup()
t.goto(35, 40)
t.pendown()
t.begin_fill()
t.circle(10)
t.end_fill()

# 😊 Smile
t.penup()
t.goto(-50, -20)
t.setheading(-60)
t.pendown()
t.circle(60, 120)

t.hideturtle()
turtle.done()