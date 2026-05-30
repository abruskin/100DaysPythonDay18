import turtle
from turtle import Turtle, Screen
import colorgram
import random

jake = Turtle()
turtle.colormode(255)
colors = colorgram.extract('Portland-Head-Lighthouse-SS.jpg', 8)

rgb_colors = [(142, 158, 188), (200, 160, 133), (73, 103, 147), (232, 213, 188), (108, 92, 69), (184, 142, 156), (53, 42, 26), (105, 84, 96)]
#
# for color in colors:
#     r = color.rgb.r
#     g = color.rgb.g
#     b = color.rgb.b
#     new_color=(r, g, b)
#     rgb_colors.append(new_color)
# print(rgb_colors)
#10 rows, 10 colors
#size 20, 50 apart

jake.shape("circle")
jake.width(20)
# jake.teleport(-330, -300)
y = -350
for n in range(14):
    jake.teleport(-330, y+50 )
    for x in range(14):
        jake.color(random.choice(rgb_colors))
        jake.stamp()
        jake.penup()
        jake.forward(50)
        y = jake.ycor()


screen = Screen()
screen.exitonclick()
