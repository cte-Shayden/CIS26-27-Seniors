# ----- The pentium fdiv test (1994). --------
# mathmaticly this is exactly 0.
# a correct procceser gives 0; the flawed pentium returned 256.
x = 4195835
y = 3145727
result = x - (x / y) * y
print("4195835 - (4195835 / 3145727) * 3145727 = ", result)
print("Formatted to 2 places: %.2f" % result)


# -- Normal roundoff is NOT a hardware bug -----
# these tiny errors happen on every correct processor, becuse most
# decimals have no exact binary form (see Common Error 11.2.1)
print(0.1 + 0.2)   # 0.30000000000000004
print("%.2f" % (0.1 + 0.2))   # 0.30
print(4.35 * 100)   # 434.99999999999994 not 435


# ------ Scale of the problem -----
print("\n\n Scale of the problem")
REPLACEMENT_COST = 475000000.   # dollars intel spent replacing chips
print("intel's replacement cost: $ %d" % REPLACEMENT_COST)
print("In Millions: $ %0.2f Million" % (REPLACEMENT_COST / 1000000.))