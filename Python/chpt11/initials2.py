### 
# section 11.12 - input and output, part 1: user input
##


# example 1 : reading text ---------
print("\n\n")
first = input("Enter your first name: ")
second = input("Enter your best friend's first name: ")

initails = first[0] + "&" + second[0]
print("Your initials are: " + initails)


# example 2 : reading an integer (two-step version)

userInput = input("How many bottles are you buying? ")
bottles = int(userInput)           # "6" ---> 6




# example 3 : reading a float (one-step version)

price = float(input("Price per bottle: "))
total = bottles * price
print("Total price: " + "$" + str(total))



# example 4 : why conversion matters
a = input("type a number: ")
b = input("type another number: ")
print("Without converting: " + a + b)
print("afterconverting: " + str(int(a) + int(b)))