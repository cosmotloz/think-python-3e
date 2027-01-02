#Exercise: The time module provides a function, also called time , that returns the number of seconds since the “Unix epoch,” which is January 1, 
#1970, 00:00:00 UTC (Coordinated Universal Timee. Use floor division and the modulus operator to compute the number of days since January 1, 1970, 
#and the current time of day in hours, minutes, and seconds.

now = time()
hours = now // 3600
#one hour is 3600 seconds, we need to see how many "3600"s fit into the number of seconds provided by "now," ignoring the decimals
minutes = now // 60
#same logic, one minute is 60 seconds
seconds = now // 1
#we need to do this to ignore the decimals, clocks don't have decimals
end = (hours)%24
#we use the modulo operator, it works to establish loops.
end1 = (minutes)%60
end2 = (seconds)%60
print(str(int(end)) + ':' + str(int(end1)) + ':' + str(int(end2)))
#maybe there's a simpler way to do this that I don't know about...

#Exercise: if you are given three sticks, you may or may not be able to arrange them in a triangle. For example, if one of the sticks is 12 inches long and
#the other two are 1 inch long, you will not be able to get the short sticks to meet in the middle. For any three lengths, there is a test to see
#if it is possible to form a triangle: If any of the three lengths is greater than the sum of the other two, then you cannot form a triangle.
#Otherwise, you can. (If the sum of two lengths equals the third, they form what is called a “degenerate” triangle.) Write a function named
#is_triangle that takes three integers as arguments, and that prints either “Yes” or “No,” depending on whether you can or cannot form a triangle
#from sticks with the given lengths. Hint: use a chained conditional.

#x, y, and z represent the three sides of the triangle. 
def is_triangle(x, y, z):
    if x > 0 and y > 0 and z > 0 and x + y >= z and y + z >= x and z + x >= y:
        print('Yes')
    else:
        print('No')
#this is simply the triangle inequality theorem. These three conditions of existence must be met simultaneously (hence the "and" operator), The ">="
#(greater than or equal to) should be used to allow for degenerate triangles, which in my opinion is imprecise, but the statement obliges us to use it.
#the sides must be positive, there is no such thing as a negative "distance".
is_triangle(6, 6, 70)   #-> No

#Exercise: the following exercises use the jupyturtle module, described in Chapter 4. Read the following function and see if you can figure out what it does.
#Then run it and see if you got it right. Adjust the values of length , angle , and factor and see what effect they have on the result. If you are
#not sure you understand how it works, try asking a virtual assistant.

import jupyturtle
from jupyturtle import forward, left, right, back, make_turtle

def draw(length):
   angle = 50
   factor = 0.6

   if length > 5:
      forward(length)
      left(angle)
      draw(factor * length)
      right(2 * angle)
      draw(factor * length)
      left(angle)
      back(length)

make_turtle()
draw(60)

#that seems difficult. It's clearly a fractal. The angle and factor are virtually arbitrary (even though the factor must be less than one, and positive).Basically,
#the function creates a figure recursively, the condition of "length" > 5 ensures that we don't keep creating the figure infinitely. Since the factor is less than
#one, the "length" will be multiplied until it is less than five, resulting in a "base-case" specimen. The smaller the factor, the greater the speed at which the
#"length" will become less than five, therefore, the figure will be smaller considering the same "length".

#Exercise: ask a virtual assistant, “What is the Koch curve?” To draw a Koch curve with length x , all you have to do is: 1. Draw a Koch curve with length x/3 .
#2. Turn left 60 degrees. 3. Draw a Koch curve with length x/3 . 4. Turn right 120 degrees. 5. Draw a Koch curve with length x/3 . 6. Turn left 60 degrees. 7.
#Draw a Koch curve with length x/3 . The exception is if x is less than 5 —in that case, you can just draw a straight line with length x . Write a function
#called koch that takes x as a parameter and draws a Koch curve with the given length.

def koch(x):
   if x >= 5:
      koch(x/3)
      left(60)
      koch(x/3)
      right(120)
      koch(x/3)
      left(60)
      koch(x/3)

   else:
      forward(x)

make_turtle(delay=0)
koch(120)

#it is a bit strange to imagine, but it's a recursion that divides 120 by powers of 3 until it reaches a number less than five. It will do this 3 times in
#total three times the number of times the Koch function was called 4 times, so 4³ = 64. There will be 64 segments, forming the fractal, following the
#instructions (left, right, etc.) recursively. The length of the line segment is 120/(3³) ≈ 4.4 . And of course, the same process will happen with any
#positive number x.
