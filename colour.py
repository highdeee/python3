#!/usr/bin/python3
import turtle
import random
y = -210
for i in range(1,10):
    color = random.choice(('red','black','orange'))
    turtle.penup()
    turtle.setposition(180, y)
    turtle.pendown()
    turtle.pencolor(color)
    turtle.forward(210)
    y +=40
turtle.done()
