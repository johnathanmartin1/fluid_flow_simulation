# -*- coding: utf-8 -*-
"""
Created on Wed Dec 14 06:09:56 2022

@author: John
"""

import turtle
from turtle import Screen, Turtle

screen = Screen()
t= Turtle('turtle')
t.speed(-1)

def dragging(x,y):
    t.ondrag(None)
    t.setheading(t.towards(x,y))
    t.goto(x,y)
    t.ondrag(dragging)
    
def clickright():
    t.clear()
    
def main():
    turtle.listen()
    t.ondrag(dragging)
    turtle.onscreenclick(clickright,3)
    screen.mainloop()
     
main()