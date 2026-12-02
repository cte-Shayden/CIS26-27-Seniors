##
# Section 11.4 Practice: Combining Assignment and arithmetic
# each shorcut operator updates a variable by using its current value.
#


# basic idea 
total = 10
cans = 4
total += cans
print("total += cans -->", total) # 14

total *= 2
print("total *= 2 -->", total) # 28

# count by one
count = 0
count += 1
count += 1
count += 1
count += 1
count += 1
count += 1
print("count =", count) # 6


# realistic use: a running total (shopping cart)
cartTotal = 0
cartTotal += 3.49  #notebook
cartTotal += 12.99 #usb drive
cartTotal += 1.25 #pencil
print("your cart total today is $", str(round(cartTotal, 2))) # 17.73