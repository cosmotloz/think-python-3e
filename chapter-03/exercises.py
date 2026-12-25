#Exercise: write a function named print_right that takes a string named text as a parameter and prints the string with enough leading spaces that the last
#letter of the string is in the 40th column of the display. Hint: use the len function, the string concatenation operator ( + ), and the string repetition
#operator ( * ).

def print_right(text):
  x = len(text)
  print(" " * (40-x) + text)
#we are replicating the empty spaces to the desired quantity, which is 40 columns, but, the length of the text must be subtracted so that it fits and its
#last letter is in the 40th column. 
print_right('oi')


#Exercise: write a function called triangle that takes a string and an integer and draws a triangle with the given height, made up of copies of the string.

def triangle(text, i):
  for u in range(i):
    print(text * (u+1))
#note that "i" represents the height of the triangle in terms of rows. The "range(i)" function generates a sequence of numbers starting from zero, for
#instance, if i = 4, the argument for "range" becomes 4, and the generated numbers are (0, 1, 2, 3), represented here by "u". Since there are four such
#numbers, the "for" loop executes 4 times. The "print" statement outputs (u+1), which prevents multiplication by zero within the print argument and
#avoids the creation of an empty line.
triangle('J', 7)

#Exercise: write a function called rectangle that takes a string and two integers and draws a rectangle with the given width and height, made up of copies of 
#the string.

def rectangle(text, b, h):
  for u in range(h):
    print(text * b)
#the command will repeat "h" lines, these lines being denoted by the string multiplied by a value "b", thus the base of the rectangle. 
rectangle('J', 3, 2)

#Exercise: The song “99 Bottles of Beer” starts with this verse:
#99 bottles of beer on the wall,
#99 bottles of beer.
#Take one down, pass it around,
#98 bottles of beer on the wall.
#Then the second verse is the same, except that it starts with 98 bottles and ends with 97. The song continues—for a very long time—until there are 0 bottles of
#beer. Write a function called bottle_verse that takes a number as a parameter and displays the verse that starts with the given number of bottles. Hint: consider
#starting with a function that can print the first, second, or last line of the verse, and then use it to write bottle_verse

def bottle_verse(i):
  print(i, 'bottles of beer on the wall')
  print(i, 'bottles of beer')
  print('Take one down, pass it around')
  print((i-1), 'bottles of beer on the wall')
#it is intuitive, i trust you!
bottle_verse(99)

#Exercise: if you want to print the whole song, you can use this for loop, which counts down from 99 to 1 . You don’t have to completely understand this example— we’ll learn
#more about for loops and the range function later.

def bottle_verse(i):
  for i in range(99, 0, -1):
    print(i, 'bottles of beer on the wall')
    print(i, 'bottles of beer')
    print('Take one down, pass it around')
    print((i-1), 'bottles of beer on the wall')
    print()

bottle_verse(99)
