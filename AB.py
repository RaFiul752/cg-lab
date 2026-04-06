import turtle

t = turtle.Turtle()
t.speed(2)

# 🔴 Draw A
t.penup()
t.goto(-100, -50)
t.pendown()

t.left(75)
t.forward(100)

t.right(150)
t.forward(100)

t.backward(50)
t.right(105)
t.forward(30)

# 🔵 Draw B
t.penup()
t.goto(50, -50)
t.setheading(90)
t.pendown()

t.forward(100)

for i in range(2):
    t.right(90)
    t.circle(-25, 180)
    t.right(90)

turtle.done()