# --------------------------------------
#. Section 11.3 Practice: Other Ways To Import Modules
# Demonstrates different ways to bring math functions into a program.
# 


#--------------------------------------
# Style 1: import specific functions by name
# ---------------------------------

from math import sqrt, ceil, floor

print("Style 1: import specific functions by name")
print("Sqrt(81) =", sqrt(81))
print("Ceil(4.2) =", ceil(4.2))
print("Floor(4.8) =", floor(4.8))

#--------------------------------------
# Style 2: import the entire module, then use module.function
# ---------------------------------

import math
print("\nStyle 2: import math")
print("Sqrt(81) =", math.sqrt(81))
print("math.pi =", math.pi)
print("math.pow(2, 5) =", math.pow(2, 5))

#--------------------------------------
# Style3: import everything with * (works, but use with caution)
# ---------------------------------

from math import *
print("\nStyle 3: import everything with *")
print("cos(0), =", cos(0))
e = 5
print("e = 5")

