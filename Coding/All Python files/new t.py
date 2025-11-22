import turtle 
t = turtle.Turtle()
colors = ["red", "blue", "green", "yellow", "purple", "orange", "pink", "gold", "cyan", "magenta", "brown", "black", "white", "gray", "violet", "indigo", "lime", "teal", "navy", "maroon", "olive", "coral", "turquoise", "peach", "lavender", "silver", "plum", "beige", "mint", "pearl", "charcoal"]
for color in colors:
    t.color(color)
    for i in range(5):
        t.forward(100)
        t.right(144)
turtle.done()
# This code uses the turtle graphics library to draw a series of colored stars.
# Each star is drawn in a different color from the predefined list.
# The turtle moves forward 100 units and turns right by 144 degrees to create a star shape.
# The turtle graphics window will remain open until closed by the user.
