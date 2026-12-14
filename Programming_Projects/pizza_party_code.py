# Name: Shayden Sloan
# Figure out how many pizzas to buy and print the cost and change.

SLICES_PER_PIZZA = 8
TAX_RATE = 0.08
CENTS_PER_DOLLAR = 100
DOLLAR = 100
QUARTER = 25
DIME = 10
NICKEL = 5
PENNY = 1

# Step 1: Ask for the party information.
organizerName = input("Organizer name: ")
numGuests = int(input("Number of guests: "))
slicesPerGuest = int(input("Slices per guest: "))
pizzaPrice = float(input("Price per pizza: $ "))
cashPaid = int(input("Cash paid (whole dollars): $ "))

# Step 2: Figure out how many pizzas are needed and the total cost.
totalSlices = numGuests * slicesPerGuest
pizzas = (totalSlices + SLICES_PER_PIZZA - 1) // SLICES_PER_PIZZA
leftoverSlices = pizzas * SLICES_PER_PIZZA - totalSlices

pizzaPriceCents = round(pizzaPrice * CENTS_PER_DOLLAR)
subtotalCents = pizzas * pizzaPriceCents
taxCents = round(subtotalCents * TAX_RATE)
totalCents = subtotalCents + taxCents
cashCents = cashPaid * CENTS_PER_DOLLAR
changeCents = cashCents - totalCents

# Step 3: Break the change into coins and print the results.
dollars = changeCents // DOLLAR
changeCents = changeCents % DOLLAR
quarters = changeCents // QUARTER
changeCents = changeCents % QUARTER
dimes = changeCents // DIME
changeCents = changeCents % DIME
nickels = changeCents // NICKEL
pennies = changeCents % NICKEL // PENNY

print()
print("PIZZA PARTY PLAN FOR", organizerName.upper())
print("=" * 32)
print("%-24s%10d" % ("Guests:", numGuests))
print("%-24s%10d" % ("Slices needed:", totalSlices))
print("%-24s%10d" % ("Pizzas to order:", pizzas))
print("%-24s%10d" % ("Leftover slices:", leftoverSlices))
print("-" * 32)
print("%-24s%10.2f" % ("Subtotal:", subtotalCents / CENTS_PER_DOLLAR))
print("%-24s%10.2f" % ("Tax (%.0f%%):" % (TAX_RATE * CENTS_PER_DOLLAR),
                       taxCents / CENTS_PER_DOLLAR))
print("%-24s%10.2f" % ("TOTAL:", totalCents / CENTS_PER_DOLLAR))
print("%-24s%10.2f" % ("Paid:", cashPaid))
print("%-24s%10.2f" % ("Change:", (cashPaid * CENTS_PER_DOLLAR
                                     - totalCents) / CENTS_PER_DOLLAR))
print("Give back: %d dollars, %d quarters, %d dimes, %d nickels, %d pennies"
      % (dollars, quarters, dimes, nickels, pennies))
