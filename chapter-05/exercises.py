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
