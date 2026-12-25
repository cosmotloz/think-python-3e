#Exercise: write a function called rectangle that draws a rectangle with given side lengths.

#Exercise: write a function called rhombus that draws a rhombus with a given side length and a given interior angle.

#Exercise: now write a more general function called parallelogram that draws a quadrilateral with parallel sides. Then rewrite rectangle and rhombus to use
#parallelogram.

#Exercise: write an appropriately general set of functions that can draw shapes like this. Hint: write a function called triangle that draws one triangular
#segment, and then a function called draw_pie that uses triangle.

#Exercise: write an appropriately general set of functions that can draw flowers like this. Hint: use arc to write a function called petal that draws one
#flower petal.

#To run this chapter, install JupyTurtle using the following command:
#!wget https://github.com/ramalho/jupyturtle/releases/download/2024-03/jupyturtle.py 

import jupyturtle

from jupyturtle import make_turtle, forward, left, right, penup, pendown

import math

def polyline(n, length, angle):
  for i in range(n):
    forward(length)
    left(angle)

def arc(radius, angle):
  arc_length = 2 * math.pi * radius * angle/360
  n = 30
  length = arc_length/n
  step_angle = angle/n
  polyline(n, length, step_angle)

def polygon(n, length):
  angle = 360/n
  polyline(n, length, angle)

def circle(radius):
  arc(radius, 360)

def jump(length):
  penup()
  forward(length)
  pendown()

def parallelogram(b, h, a):
  for i in range(2):
    forward(b)
    left(a)
    forward(h)
    left(180-a)

def rectangle(b, h):
  parallelogram(b, h, 90)

def rhombus(l, a):
  parallelogram(l, l, a)

def triangle(r, a):
  right(a)
  forward(r)
  left(90+a)
  forward(2*(r*math.sin(a*math.pi/180)))
  left(90+a)
  forward(r)
  left(180-a)

def draw_pie(n, r):
  a = 360/n
  for i in range(n):
    triangle(r, a/2)
    left(a)

def petal(x, y):
  for i in range(2):
    arc(x, y)
    left(180-y)

def flower(n, x, y):
  for i in range(n):
    petal(x, y)
    left(360.0/n)

make_turtle()
rectangle(80, 40)

make_turtle()
rhombus(50, 60)

make_turtle()
parallelogram(60, 30, 30)

make_turtle(delay=0, width=800, height=800)
draw_pie(6, 50)

make_turtle(delay=0, width=800, height=800)
flower(6, 50, 60)
