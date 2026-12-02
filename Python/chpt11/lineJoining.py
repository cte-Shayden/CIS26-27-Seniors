##
# section 11.5 Practice: Line joining
# Selecting long statements acrsoss multiple lines
#

from math import sqrt
a = 1
b = -3
c = 2


# implicent joining (break lines inside parentheses)
# this is the prefered style
x1 = ((-b + sqrt(b**2 - 4 * a * c)) 
/ (2 * a))
print("x1 (parentheses) =", x1)

# explicit joininh: end lines with a backslash
# works but nothing may follow the backslash  not even a space
x2 = (-b - sqrt(b**2 - 4 * a * c)) \
/ (2 * a)
print("x2 (backslash) =", x2)