# section 11.13 - writing simple programs
# vending machine that gives change in dollar coins and quarters

# The 7-step process 

# 1. Understand the problem: input = bill value, item price; ouput = dollar coins and quarters
# 2. work an example by hand: $5 bill, $2.25 item ---> $2.75 change
#.    -----> 275 pennies ---> 2 dollar coins, 75 left ---> 3 quarters
# 3. pseudocode:
#      change due = 100 * bill value - item price in pennies
#      dollar coins = change due // 100
#      change due = change due % 100
#      quarters = change due // 25
#. 4. variables and constants: all integers (we will use // and %)
# 5. turn pseudocode into python
# 6 add input and output 
# 7. put it together, test with the hand example
# First Test Case: 5 and 225
# Second Test Case: 10 and 850
# Third Test Case: 25 and 2225
##
print("\n\n========= Vending Machine =========")
# constants
PENNIES_PER_DOLLAR = 100
PENNIES_PER_QUARTER = 25

# Input (step 6)
billValue = int(input("Enter bill value(1 = $1 bill, 5 = $5 bill ect) "))
itemPrice = float(input("Enter item price in pennies "))


# Computations 
changeDue =  PENNIES_PER_DOLLAR * billValue - itemPrice
dollarCoins = changeDue // PENNIES_PER_DOLLAR
changeDue = changeDue % PENNIES_PER_DOLLAR
quarters = changeDue // PENNIES_PER_QUARTER

# Output (step 6)
print("Dollar coins: %6d" % dollarCoins)
print("Quarters:     %6d" % quarters) 
print("========= End of Transaction =========\n\n")