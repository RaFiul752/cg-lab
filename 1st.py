import turtle

t = turtle.Turtle()

# 🔹 Draw Line
t.forward(100)

# একটু দূরে যাও
t.penup()
t.goto(-200, 0)
t.pendown()

# 🔵 Draw Circle
t.circle(50)

# আবার একটু দূরে যাও
t.penup()
t.goto(50, -50)
t.pendown()

# 🔴 Draw Rectangle
for i in range(2):
    t.forward(120)
    t.right(90)
    t.forward(60)
    t.right(90)

turtle.done()