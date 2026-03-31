from turtle import *

k=60
screensize(5000,5000)
tracer(0)
pendown()
right(90)
for i in range (1,8):
    forward(11*k)
    right(45)
    forward(8*k)
    right(135)
penup()
for x in range(-50,50):
    for y in range(-50,50):
        goto(x*k,y*k)
        dot(3)
done()