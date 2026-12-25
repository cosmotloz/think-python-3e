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
