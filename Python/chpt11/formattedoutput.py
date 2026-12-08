# section 11.12 - input and output, part 2: formatted output
##

price= 2.215962441314554
quantity = 24
item = "Soda"

# unformatted versus formatted 
print("Unformatted: ", price) 
print("Formatted:   %.2f" % price)




# ------- field width right-justified in 10 characters
print("[%10.2f]" % price)




# ---- The three basic specifiers
print("%d" % quantity)
print("%f" % price)
print("%s" % item)



# specifier cheat sheet brackets show the field
print("[%5d]" % 24)             # [   24]
print("[%05d]" % 24)            # [00024]
print("[%+5d]" % 24)            # [  +24]
print("[%9s]" % "Price:")            # [    Price:]
print("[%-9s]" % "Price:")            # [Price:    ]
print("%d%% % 50.2f")         # 50%


# ----- Several values at once: use parentheses and match left to right
total = quantity * 1.25
print("quantity: %d  total: %10.2f" % (quantity, total))

# --- a neat table : left-justifiy tables right justify numbers
print("%-10s %10.2f" % ("Quantity:", quantity))
print("%-10s %10.2f" % ("Total:", total))


# -- formatting also fixes roundoff dislpay common error 11.2.1
print("%2.2f" % price)