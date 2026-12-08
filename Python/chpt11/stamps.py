# section 11.14 Worked Example: computing the cost of stamps
# a stamp machine takes dollar bills, gives first class stamps
# and returns the change as penny stamps

# The 7-step process 

# 1. Understand the problem: input = bill value, item price; ouput = dollar coins and quarters
# 2. work an example by hand: $5 bill, $2.25 item ---> $2.75 change
#.    -----> 275 pennies ---> 2 dollar coins, 75 left ---> 3 quarters
# 3. pseudocode: 
    # read the number of dollars from the user
    # convert dollars to pennies (dollars * 100)
    # First-class stamps = pennies // stamp price
    # change = pennies - first-class stamps * stamp price
    # print the number of first-class stamps
    # print the number of penny stamps (change)

#      
#. 4. variables and constants: all integers (we will use // and %)
# 5. turn pseudocode into python
# 6 add input and output 
# 7. put it together, test with the hand example
# First Test Case: 1
# Second Test Case: 5
# Third Test Case: 10
##

# the book uses 49 cent stamps. create a constants for the things we do know
FIRST_CLASS_STAMP_PRICE = 49   # cents
PENNIES_PER_DOLLAR = 100  

dollars = int(input("Enter the number of dollars: "))

firstClassStamps = PENNIES_PER_DOLLAR * dollars // FIRST_CLASS_STAMP_PRICE
change = PENNIES_PER_DOLLAR * dollars - firstClassStamps * FIRST_CLASS_STAMP_PRICE
print("First-class stamps: %6d" % firstClassStamps)
print("Penny stamps: %12d" % change)
