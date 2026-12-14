# # Pizza Party Planner

# ## Part A

# ### party

# 17 guests, 2 slices each, `$10.75` pizzas, and `$60` cash.

# 1. Total slices: `17 * 2 = 34`.
# 2. Pizzas: `(34 + 7) // 8 = 5`.
# 3. Leftover slices: `5 * 8 - 34 = 6`.
# 4. Each pizza is `$10.75`, or `1,075` cents. Subtotal: `5 * 1,075 = 5,375` cents.
# 5. Tax: `round(5,375 * 0.08) = 430` cents. Total: `5,375 + 430 = 5,805` cents.
# 6. Change: `6,000 - 5,805 = 195` cents.
# 7. `195 // 100 = 1` dollar, with 95 cents left. `95 // 25 = 3` quarters, with 20 cents left. `20 // 10 = 2` dimes, with nothing left. That's 0 nickels and 0 pennies.

# ## Part C: Concept questions

# 1. It prints `Total···|·126.26|`. Each `·` is one space.

# 2. Computers can have tiny errors when they do math with dollar amounts like `4.35`. Using cents as whole numbers avoids those errors and makes the change come out right to the penny.

# 3. Adding 7 makes the answer go up to the next pizza if there are any slices left over. If the slices divide evenly by 8, it does not add another pizza. For 69 slices, `(69 + 7) // 8 = 9`; for 72, `(72 + 7) // 8 = 9`; and for 73, `(73 + 7) // 8 = 10`.

# 4.  `drawOval` `(50, 60)` top left corner of the circle. radius is 100 subtract 100 from the center: `(150 - 100, 160 - 100) = (50, 60)`.

# 5. The Pentium chip had issues that made it give a wrong answer for some calculations. Python's `434.99999999999994` is different: it's just a rounding issue because `4.35` can't be stored as a binary number. The Pentium was just wrong, but python is a built in rounding issue.
