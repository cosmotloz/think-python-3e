#Exercise: round() behavior with .5. What rule does round() follow when a number ends in 0.5?

print(round(42.5))   # -> 42
print(round(43.5))   # -> 44
print(round(44.5))   # -> 44
print(round(45.5))   # -> 46
print(round(46.5))   # -> 46
print(round(47.5))   # -> 48

#round() rounds to the nearest even number when the value is exactly .5.
#I was curious to find out the reason for this convention. I discovered that always rounding
#up or always rounding down can, on a large scale, distort the original result more than
#rounding up sometimes and down at other times, which is exactly how this type of rounding works.

#Exercise: you can use a minus sign to make a negative number like -2. What happens if you put a 
#plus sign before a number? What about 2++2? What happens if you have two values with no operator 
#between them, like 4 2? If you call a function like round(42.5), what happens if you leave out one
#or both parentheses?

print(+2)   # -> 2
print(2++2)   #-> 4
#print(4 2)   #-> SyntaxError: invalid syntax. Perhaps you forgot a comma?
#round42.5)   #-> SyntaxError: unmatched ')’

#placing a plus sign before a number returns the number itself, with the plus sign omitted. Placing
#two consecutive plus signs between two numbers results in the standard addition of those numbers,
#as like signs yield positive results in multiplication-like operations. In all other cases, the
#result is a syntax error due to invalid syntax.

#Exercise: what is the type of the value of the following expressions? Make your best guess for each
#one, and then use type to find out.
#765; 2.718; '2 pi'; abs(-7); abs(-7.0); abs; int; type .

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

#Exercise: how many seconds are there in 42 minutes 42 seconds? How many miles are there in 10 kilometers? Hint:
#there are 1.61 kilometers in a mile. If you run a 10 kilometer race in 42 minutes 42 seconds, what is
#your average pace in seconds per mile? What is your average pace in minutes and seconds per mile?

#responding respectively, in 42 minutes there are 60 seconds per minute, that is
print(42*60)   #-> 2520
#so we must add that to the remaining 42 seconds, thus
print(2520 + 42)   #-> 2562
#that is 2562 seconds.
#since one mile is 1.61 km, we need to see how many miles fit into 10 km. The conventional operation for this is
#division, thus
print(10/1.61)   #-> 6.211180124223602
#that is ~6.21 miles
#since 10 km is ~6.21 mi, and 42 minutes and 42 seconds is 2562 seconds in total, we only need to compare the
#variations in a ratio (according to the order set), thus
print(2562/6.21)   #-> 412.56038647342996
#that is ~412.5 s/mi
#since it is 42 minutes and 42 seconds, one half is already converted, we need to know how many 60s fit into 42s
print(42/60)   #-> 0.7
#simply add 42 + 0.7
print(42 + 0.7)   #-> 42.7
#that is 42.7 minutes. Given this, we have a variation of 42.7 minutes in relation to the variation of 6.21 miles
print(42.7/6.21)   #-> 6.876006441223833
#that is ~6.876 min/mi. But we need to convert the fractional part back to seconds, it is understood that for
#every 0.876 minutes there are 60 seconds. 
print(0.876*60)   #-> 52.56
#that is ~6:53/mi
