# section 11.27 - programming projects

# number 1: Convert letter-size paper dimensions to millimeters.
print("\n========= Project 1 =========")
# Constants
MILLIMETERS_PER_INCH = 25.4
PAPER_WIDTH_INCHES = 8.5
PAPER_LENGTH_INCHES = 11

# Computations
paperWidthMillimeters = PAPER_WIDTH_INCHES * MILLIMETERS_PER_INCH
paperLengthMillimeters = PAPER_LENGTH_INCHES * MILLIMETERS_PER_INCH

# Output
print("Width:  %7.1f millimeters" % paperWidthMillimeters)
print("Length: %7.1f millimeters" % paperLengthMillimeters)


# number 2: Calculate the perimeter and diagonal of letter-size paper.
print("\n========= Project 2 =========")

# Computations
perimeter = 2 * (PAPER_WIDTH_INCHES + PAPER_LENGTH_INCHES)
diagonal = (
    PAPER_WIDTH_INCHES * PAPER_WIDTH_INCHES
    + PAPER_LENGTH_INCHES * PAPER_LENGTH_INCHES
) ** 0.5

# Output
print("Perimeter: %5.2f inches" % perimeter)
print("Diagonal:  %5.2f inches" % diagonal)


# number 3: Display the square, cube, and fourth power of a number.
print("\n========= Project 3 =========")
# Input
number = float(input("Enter a number: "))

# Computations
square = number * number
cube = square * number
fourthPower = number**4

# Output
print("Square:       %g" % square)
print("Cube:         %g" % cube)
print("Fourth power: %g" % fourthPower)


# number 4: Display calculations for two integers.
print("\n========= Project 4 =========")
# Input
firstInteger = int(input("Enter the first integer: "))
secondInteger = int(input("Enter the second integer: "))

# Computations
sumOfIntegers = firstInteger + secondInteger
difference = firstInteger - secondInteger
product = firstInteger * secondInteger
average = (firstInteger + secondInteger) / 2
distance = abs(firstInteger - secondInteger)
maximum = max(firstInteger, secondInteger)
minimum = min(firstInteger, secondInteger)

# Output
print("Sum: %d" % sumOfIntegers)
print("Difference: %d" % difference)
print("Product: %d" % product)
print("Average: %g" % average)
print("Distance: %d" % distance)
print("Maximum: %d" % maximum)
print("Minimum: %d" % minimum)


# number 5: Display the calculations with aligned output.
print("\n========= Project 5 =========")
# Input
firstInteger = int(input("Enter the first integer: "))
secondInteger = int(input("Enter the second integer: "))

# Computations
sumOfIntegers = firstInteger + secondInteger
difference = firstInteger - secondInteger
product = firstInteger * secondInteger
average = (firstInteger + secondInteger) / 2
distance = abs(firstInteger - secondInteger)
maximum = max(firstInteger, secondInteger)
minimum = min(firstInteger, secondInteger)

# Output
print("%-17s%d" % ("Sum:", sumOfIntegers))
print("%-17s%d" % ("Difference:", difference))
print("%-17s%d" % ("Product:", product))
print("%-17s%.2f" % ("Average:", average))
print("%-17s%d" % ("Distance:", distance))
print("%-17s%d" % ("Maximum:", maximum))
print("%-17s%d" % ("Minimum:", minimum))


# number 6: Convert a measurement in meters to miles, feet, and inches.
print("\n========= Project 6 =========")
# Constants
METERS_PER_MILE = 1609.344
METERS_PER_FOOT = 0.3048
METERS_PER_INCH = 0.0254

# Input
meters = float(input("Enter a measurement in meters: "))

# Computations
miles = meters / METERS_PER_MILE
feet = meters / METERS_PER_FOOT
inches = meters / METERS_PER_INCH

# Output
print("Miles:  %.2f" % miles)
print("Feet:   %.2f" % feet)
print("Inches: %.2f" % inches)


# number 7: Calculate measurements for a circle and a sphere.
print("\n========= Project 7 =========")
# Constants
PI = 3.14159

# Input
radius = float(input("Enter the radius: "))

# Computations
circleArea = PI * radius * radius
circumference = 2 * PI * radius
sphereVolume = (4 / 3) * PI * radius * radius * radius
sphereSurfaceArea = 4 * PI * radius * radius

# Output
print("Circle area:          %.2f" % circleArea)
print("Circle circumference: %.2f" % circumference)
print("Sphere volume:        %.2f" % sphereVolume)
print("Sphere surface area:  %.2f" % sphereSurfaceArea)


# number 8: Calculate measurements for a rectangle.
print("\n========= Project 8 =========")
# Input
width = float(input("Enter the width of the rectangle: "))
length = float(input("Enter the length of the rectangle: "))

# Computations
rectangleArea = width * length
rectanglePerimeter = 2 * (width + length)
diagonal = (width * width + length * length) ** 0.5

# Output
print("Area:      %.2f" % rectangleArea)
print("Perimeter: %.2f" % rectanglePerimeter)
print("Diagonal:  %.2f" % diagonal)


# number 9: Give change when the customer pays with a bill and quarters.
print("\n========= Project 9 =========")
# Constants
PENNIES_PER_DOLLAR = 100
PENNIES_PER_QUARTER = 25

# Input
billValue = int(input("Enter bill value (1 = $1 bill, 5 = $5 bill, etc.): "))
quartersInserted = int(input("Enter number of quarters: "))
itemPrice = int(input("Enter item price in pennies: "))

# Computations
changeDue = (
    PENNIES_PER_DOLLAR * billValue
    + PENNIES_PER_QUARTER * quartersInserted
    - itemPrice
)
dollarCoins = changeDue // PENNIES_PER_DOLLAR
changeDue = changeDue % PENNIES_PER_DOLLAR
quarters = changeDue // PENNIES_PER_QUARTER

# Output
print("Dollar coins: %6d" % dollarCoins)
print("Quarters:     %6d" % quarters)


# number 10: Compare the five-year cost of owning a car.
# Pseudocode:
#   get the car cost, miles driven per year, gas price, miles per gallon,
#       and resale value after five years
#   find gallons used in five years
#   find the fuel cost
#   total cost = car cost - resale value + fuel cost
#   print the fuel cost and total cost
print("\n========= Project 10 =========")
# Input
carCost = float(input("Enter the cost of the new car: "))
milesPerYear = float(input("Enter estimated miles driven per year: "))
gasPrice = float(input("Enter estimated gas price per gallon: "))
milesPerGallon = float(input("Enter car efficiency in miles per gallon: "))
resaleValue = float(input("Enter estimated resale value after five years: "))

# Computations
fuelCost = 5 * milesPerYear / milesPerGallon * gasPrice
totalCost = carCost - resaleValue + fuelCost

# Output
print("Five-year fuel cost: $%.2f" % fuelCost)
print("Five-year total cost: $%.2f" % totalCost)

