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

#please be clear that i am only explaining the exercises, many functions will not be explained here because they are not part of the questions asked in the
#exercises. They have already been explained in the book itself.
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

#b = base, h = height, a = angle.
def parallelogram(b, h, a):
  for i in range(2):
    forward(b)
    left(a)
    forward(h)
    left(180-a)
#move the turtle "b" units forward to build the base, then turn it left by "a" degrees, this sets up the height, so set the height by moving "h" units
#forward, and turn left again by "180-a" degrees (this is because, when talking about exterior angles, keep in mind that the sum of the exterior angles of
#a convex polygon is always 360°, and keep in mind that opposite exterior angles are equal, setting up the equation, express the required exterior angle in
#terms of “a”). Great, you now have half a rectangle, repeat the process using a loop function.

def rectangle(b, h):
  parallelogram(b, h, 90)
#a rectangle is simply a parallelogram where all angles are right angles.

def rhombus(l, a):
  parallelogram(l, l, a)
#a rhombus is simply a parallelogram with an equivalent base and height.

#r = radius, a = angle.
def triangle(r, a):
  right(a)
  forward(r)
  left(90+a)
  forward(2*(r*math.sin(a*math.pi/180)))
  left(90+a)
  forward(r)
  left(180-a)
#draw an horizontal isosceles triangle contained within a polygon.  
#detailed logic in notes.md (isosceles triangle geometry).

#θ = peak angle of each isosceles triangle 
def draw_pie(n, r):
  θ = 360/n
#each angle of the peak will be 360° divided by the number of triangles (components of 360°)
  for i in range(n):
    triangle(r, θ/2)
    left(θ)
#repeat "n" triangles. Make the triangle point towards its own midpoint of the base, when finished, it should turn θ degrees to the left to create
#the new triangle. 

#x = radius, y = angle.
def petal(x, y):
  for i in range(2):
    arc(x, y)
    left(180-y)
#draw the arc in y degrees, point the turtle towards its own center, turning it upside down (180°) minus the angle of the arc itself.

def flower(n, x, y):
  for i in range(n):
    petal(x, y)
    left(360/n)
#make "n" petals, the angle you must turn to make each petal is precisely the imaginary central circle divided into "n" points.

make_turtle()
rectangle(80, 40)

make_turtle()
rhombus(50, 60)

make_turtle()
parallelogram(60, 30, 30)

make_turtle(delay=0, width=800, height=800)
draw_pie(6, 50)
#set the delay to 0 to make the drawing come out faster. Increase the canvas size if it's insufficient.

make_turtle(delay=0, width=800, height=800)
flower(6, 50, 60)
