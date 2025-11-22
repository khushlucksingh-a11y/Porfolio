import turtle

t = turtle.Turtle()
t.speed(3)
t.pensize(5)

def draw_K(x, y):
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.goto(x, y + 100)         # Vertical line
    t.penup()
    t.goto(x, y + 50)          # Middle point for diagonals
    t.pendown()
    t.goto(x + 30, y + 100)    # Upper diagonal
    t.penup()
    t.goto(x, y + 50)
    t.pendown()
    t.goto(x + 30, y)          # Lower diagonal


def draw_H(x, y):
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.goto(x, y + 100)
    t.penup()
    t.goto(x + 30, y)
    t.pendown()
    t.goto(x + 30, y + 100)
    t.penup()
    t.goto(x, y + 50)
    t.pendown()
    t.goto(x + 30, y + 50)

def draw_U(x, y):
    t.penup()
    t.goto(x, y + 100)
    t.pendown()
    t.goto(x, y)
    t.goto(x + 30, y)
    t.goto(x + 30, y + 100)

def draw_S(x, y):
    t.penup()
    t.goto(x + 30, y + 100)
    t.pendown()
    t.goto(x, y + 100)
    t.goto(x, y + 50)
    t.goto(x + 30, y + 50)
    t.goto(x + 30, y)
    t.goto(x, y)

def draw_L(x, y):
    t.penup()
    t.goto(x, y + 100)
    t.pendown()
    t.goto(x, y)
    t.goto(x + 30, y)

def draw_C(x, y):
    t.penup()
    t.goto(x + 30, y + 100)
    t.pendown()
    t.goto(x, y + 100)
    t.goto(x, y)
    t.goto(x + 30, y)

def draw_K_again(x, y):
    draw_K(x, y)

# Coordinates to start each letter
start_x = -300
spacing = 50

draw_K(start_x, 0)
draw_H(start_x + spacing, 0)
draw_U(start_x + spacing * 2, 0)
draw_S(start_x + spacing * 3, 0)
draw_H(start_x + spacing * 4, 0)
draw_L(start_x + spacing * 5, 0)
draw_U(start_x + spacing * 6, 0)
draw_C(start_x + spacing * 7, 0)
draw_K(start_x + spacing * 8, 0)

turtle.done()
