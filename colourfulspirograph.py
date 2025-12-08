from turtle import *

speed(0)
bgcolor("black")

colors = ["red", "purple", "blue", "green", "orange", "yellow"]

for i in range(360):
    pencolor(colors[i%6])
    width(i / 250 + 1)
    forward(i)
    left(59)

hideturtle()
exitonclick()