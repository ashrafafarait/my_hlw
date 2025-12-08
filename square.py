from turtle import *

speed(1)
bgcolor("black")

penup()
goto(-350, 100)
pendown()
pensize(5)
color("magenta")

for i in range(4):
    forward(150)
    left(90)


penup()
goto(-175, 100)
pendown()

for i in ["yellow", "red", "blue", "purple"]:
    color(i)
    forward(150)
    left(90)


penup()
goto(0, 100)
color("orange", "yellow")
pendown()
begin_fill()
for i in range(4):
    forward(150)
    left(90)
end_fill()

hideturtle()

exitonclick()