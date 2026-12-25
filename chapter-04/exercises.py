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
#note that we want to create a polygon defined by isosceles triangles, it is helpful to mentally visualize parts of this polygon to guide your process.
#You want to construct an initial isosceles triangle oriented horizontally, pointing directly to the right. To do this, turn the turtle to the right by an
#angle equal to half of the apex angle of an adjacent (imaginary) triangle, let’s call this half-angle "a". Next, move forward by "r" units, this forms the
#radius extending from the center to the polygon's vertex. Then, turn left by "90 + a" degrees. Since we are constructing a horizontal triangle, we need to
#turn 90 degrees to the left, plus the angle "a" (compensating for the initial rightward turn). From there, move forward to construct the base. If you
##imagine this isosceles triangle bisected by the line splitting its apex angle ("2a"), you can see (using the sine ratio within the resulting right-angled
##triangle) that half of the base is equal to "r × sin(a)." Note, however, that the angle must be expressed in radians, as the `math` module only accepts
#radians, perform this conversion directly within the sine function's argument. Finally, to obtain the full length of the base, simply multiply the result
#("r × sin(a)") by two, and move forward by that distance to complete the base.  Turn the turtle to the left by "90+a", a result derived from the fact that
#the sum of the interior angles of a triangle is 180°, and since the triangle is isosceles, the angles opposite the congruent sides are also equal, given
#that the apex angle is "2a," the angle in question must be "90+a" (you can work out the arithmetic and geometric steps yourself). Move the turtle forward
#by "r" units to complete the final side, then reorient the turtle to prepare for the next triangle by aiming it toward the triangle's own midpoint. To do
#this, turn the turtle toward the opposite side (180° to the left), while subtracting the angle "a", which represents half of the apex angle, to make the
#necessary adjustment (i definitely dont know if i'll continue explaining small details with so much effort)

def draw_pie(n, r):
  a = 360/n
  for i in range(n):
    triangle(r, a/2)
    left(a)
#soon

def petal(x, y):
  for i in range(2):
    arc(x, y)
    left(180-y)
#soon

def flower(n, x, y):
  for i in range(n):
    petal(x, y)
    left(360.0/n)
#soon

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
