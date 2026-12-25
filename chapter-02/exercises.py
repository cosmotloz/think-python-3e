#Exercise: we’ve seen that n = 17 is legal. What about 17 = n ? How about x = y = 1 ?
#In some languages every statement ends with a semicolon ( ; ). What happens if you
#put a semicolon at the end of a Python statement? What if you put a period at the
#end of a statement? What happens if you spell the name of a module wrong and try to
#import maath ?

#responding respectively,
#print(17 = n)   #-> SyntaxError: expression cannot contain assignment, perhaps you meant "=="?
#syntax error, you cannot define variables with that notion of commutation. Moving on to the next questions
#print(x = y = 1)   #-> SyntaxError: invalid syntax
print("Hello World");   #-> Hello World
#print("Hello World").   #-> SyntaxError: invalid syntax
#nothing out of the ordinary happens; there is a syntax error (respectively).
#import maath   #-> ModuleNotFoundError: No module named 'maath’
#no modules were found with the name.

#Exercise: part 1. The volume of a sphere with radius r is 4/3 πr³. What is the volume of
#a sphere with radius 5? Start with a variable named radius and then assign the result to
#avariable named volume. Display the result. Add comments to indicate that radius is in
#centimeters and volume is in cubic centimeters. Part 2. A rule of trigonometry says that
#for any value of x, (cos x)² + (sin x)² = 1. Let’s see if it’s true for a specific value of
#x like 42. Create a variable named x with this value. Then use math.cos and math.sin to
#compute the sine and cosine of x, and the sum of their squares. The result should be close
#to 1. It might not be exactly 1 because floating-point arithmetic is not exact—it is only
#approximately correct. Part 3. In addition to pi, the other variable defined in the math
#module is e, which represents the base of the natural logarithm, written in math notation
#as e. If you are not familiar with this value, ask a virtual assistant “What is math.e?”
#Now let’s compute e² three ways: * Use math.e and the exponentiation operator (\*\*).
#* Use math.pow to raise math.e to the power 2. * Use math.exp, which takes as an argument
#a value, x, and computes eˣ. 

import math

#the radius is in cm
radius = 5
#The volume is in cm³ and approximate. It is simply the formula given earlier, with each respective variable substituted. 
volume = (4/3) * math.pi * math.pow(radius, 3)
#just call the function now.
print('the volume is', volume)   #-> the volume is 523.5987755982989

#use mathematical operations correctly
x = math.pow(math.sin(42), 2) + math.pow(math.cos(42), 2)
print('the value of x is', x)   #-> the value of x is é 1.0

#use mathematical operations correctly
i = math.e ** 2
ii = math.pow(math.e, 2)
iii = math.exp(2)
print (i, ii, iii)   #-> 7.3890560989306495 7.3890560989306495 7.38905609893065
