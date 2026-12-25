#Exercise: round() behavior with .5. What rule does round() follow when a number ends in 0.5?

print(round(42.5))   # -> 42
print(round(43.5))   # -> 44
print(round(44.5))   # -> 44
print(round(45.5))   # -> 46
print(round(46.5))   # -> 46
print(round(47.5))   # -> 48

#round() rounds to the nearest even number when the value is exactly .5
#I was curious to find out the reason for this convention. I discovered that always rounding
#up or always rounding down can, on a large scale, distort the original result more than
#rounding up sometimes and down at other times, which is exactly how this type of rounding works.

#Exercise: you can use a minus sign to make a negative number like -2. What happens if you put a 
#plus sign before a number? What about 2++2? What happens if you have two values with no operator 
#between them, like 4 2? If you call a function like round(42.5), what happens if you leave out one
#or both parentheses?

print(+2)   # -> 2
print(2++2)   #-> 4
print(4 2)   #-> SyntaxError: invalid syntax. Perhaps you forgot a comma?
round42.5)   #-> SyntaxError: unmatched ')’

#Placing a plus sign before a number returns the number itself, with the plus sign omitted. Placing
#two consecutive plus signs between two numbers results in the standard addition of those numbers,
#as like signs yield positive results in multiplication-like operations. In all other cases, the
#result is a syntax error due to invalid syntax.

#Exercise: what is the type of the value of the following expressions? Make your best guess for each
#one, and then use type to find out.
765; 2.718; '2 pi'; abs(-7); abs(-7.0); abs; int; type .

print(type(765))   #-> <class 'int'>
print(type(2.718))   #-> <class 'float'>
print(type('2 pi'))   #-> <class 'str'>
print(type(abs(-7)))   #-> <class 'int'>
print(type(abs(-7.0)))   #-> <class 'float'>
print(type(abs))   #-> <class 'builtin_function_or_method'>
print(type(int))   #-> <class 'type'>
print(type(type))   #-> <class 'type'>

#the results were as expected. Although I am not familiar with the <class 'builtin_function_or_method'>.
#I wonder why non-integer numbers are called "floating-point" (or simply "floats"), perhaps it has
#something to do with discrete versus continuous units, or the Cartesian plane.
