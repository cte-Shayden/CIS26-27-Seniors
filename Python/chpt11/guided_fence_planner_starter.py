##
#  GUIDED PROJECT: Fence Planner   (Sections 11.3 - 11.7)
#  Your name:Shayden sloan
#
#  STEP 1 - UNDERSTAND THE PROBLEM
#    A fence has a post at BOTH ends. Posts may be no farther apart than
#    a maximum spacing. Each section between two posts needs 2 rails.
#    Posts cost $12.50, rails cost $9.00, and there is 8% sales tax.
#
#  STEP 2 - DO IT BY HAND  (fence 50 ft, max spacing 8 ft)
#    50 / 8 = __6.25_ sections  -> round ___up___ -> ___7___ sections
#    Posts = sections + 1        = __7____
#    Actual spacing = 50 / __7__  = __7.14____ ft
#    Posts cost:        8 x $12.50 = 100.00           
#    Rails cost:       7x 2 x $9.00 = 126.00            $______
#    Subtotal:                     $__226.00__
#    Tax:               226 x 0.08 = 18.08            $______
#    Total:                        $__244.08__
#
#  STEP 3 - ALGORITHM  (write it in plain English)
#    sections = _________round up (fence length / max spacing)_____________________
#    posts    = _______sections + 1_______________________
#    spacing  = ____fence length / sections__________________________
#    cost     = _______posts x post price + sections x 2 x rail price, then add tax_______________________
#

# STEP 4 - IMPORTS: import ONLY the function you need from math
from math import ceil

# Constants
POST_PRICE = 12.50
RAIL_PRICE = 9.00
RAILS_PER_SECTION = 2
TAX_RATE = 0.08

# STEP 5 - INPUT: read the fence length and max spacing as floats
fenceLength = float(input("Length of fence in feet: "))
MaxSpacing = float(input("Maximum distance between posts in feet: "))

# STEP 6 - COMPUTE: sections, posts, actual spacing
numSections = ceil(fenceLength / MaxSpacing)
numPosts = numSections + 1
actualSpacing = fenceLength / numSections

#   Build totalCost as a running total using += (posts, then rails),
#   then apply tax with a single *= statement
totalCost = 0.0
totalCost += numPosts * POST_PRICE
totalCost += numSections * RAILS_PER_SECTION * RAIL_PRICE
totalCost *= (1 + TAX_RATE)


# STEP 7 - OUTPUT: print sections, posts, spacing, and total cost.
#   Split at least one long print statement across two lines
#   (inside the parentheses!)
print("Sections needed:", numSections)
print("Posts needed:", numPosts)
print("Posts will be",
      round(actualSpacing, 2), "feet apart")
print("Total cost with tax: $", 
      round(totalCost, 2))

# STEP 8 - TEST: run with 50 and 8. Does it match your hand calculation?
#   Then try 48 and 8. Predict the answer first!
