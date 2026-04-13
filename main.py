from turtle import *

t1 = Turtle()
t1.color('aquamarine')
t1.speed(4)
t1.pens = 5
t1.pensize(t1.pens)
t1.shape('circle')
t1.pendown()

def draw(x, y):  #Объявляем функцию которая срабатывает когда зажимают черепаху,  x и y передаём в качестве координат курсора
    t1.goto(x, y)

t1.ondrag(draw)  # Подписка на событие перетаскивания черепахи

scr = t1.getscreen()  #создаём и оживляем экран

def move(x, y):
    t1.penup()
    t1.goto(x, y)
    t1.pendown()

scr.onscreenclick(move)   #это подписка на событие клик по экрану
scr.listen()   #Заставляем экран слышать команды поступающие от клавиатуры

def green():
    t1.color('green')
def white():
    t1.color('white')
def blue():
    t1.color('blue')
def olive():
    t1.color('dark olive green')
def black():
    t1.color('black')
def red():
    t1.color('red')
def brown():
    t1.color('brown')
def zaliv1():
    t1.begin_fill()
def zaliv2():
    t1.end_fill()
def pen1():
    t1.pens += 1
    t1.pensize(t1.pens)
def pen2():
    t1.pens -= 1
    t1.pensize(t1.pens)
def up():
    t1.goto(t1.xcor(), t1.ycor() + 5)
def niz():
    t1.goto(t1.xcor(), t1.ycor() - 5)
def left():
    t1.goto(t1.xcor() - 5, t1.ycor())
def right():
    t1.goto(t1.xcor() + 5, t1.ycor())
scr.onkey(white, 'f')
scr.onkey(green, 'g')
scr.onkey(blue, 'h')
scr.onkey(olive, 'j')
scr.onkey(black, 'k')
scr.onkey(red, 'l')
scr.onkey(brown, 'e')
scr.onkey(zaliv1, 'r')
scr.onkey(zaliv2, 't')
scr.onkey(pen1, 'y')
scr.onkey(pen2, 'u')
scr.onkey(up, 'Up')
scr.onkey(niz, 'Down')
scr.onkey(left, 'Left')
scr.onkey(right, 'Right')
