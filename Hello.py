import turtle

screen = turtle.Screen()
t = turtle.Turtle()

t.hideturtle()
t.penup()

# Position set
t.goto(0, 0)

# Color list
colors = ['red']

text = "Hello World"

# Write each letter in different color
x_pos = -100

for i, letter in enumerate(text):
    t.goto(x_pos, 0)
    t.color(colors[i % len(colors)])
    t.write(letter, font=("Arial", 20, "normal"))
    x_pos += 30   # spacing between letters

turtle.done()