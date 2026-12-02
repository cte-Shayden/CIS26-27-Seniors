# Senior Badge Builder
# This program builds a printable class badge from a few pieces of data.
# not dealing with input function yet, all hardcoded 

# ------------ 
# Step 1 - Store the data that we need
# -------------
firstName = "Shayden"
lastName = "Sloan"
gradYear = 2027
program = "Computer & Information Science"
motto = "FIO - Figure It Out"
idText = " 1234 "

# ------------ 
# Step 2 - Build names with indexing methods and concatenation
# ------------
fullName = firstName + " " + lastName
initials = firstName[0] + lastName[0]
lastLetter = lastName[len(lastName) - 1]

# Username: first initial + last name all lowercase + last two digits of grad year
# grad year - currently an int, so it needs to be converted
yearText = str(gradYear)
username = (firstName[0] + lastName).lower() + yearText[2] + yearText[3]

# ------------ 
# Step 3 - Convert between numbers and strings
# ------------
studentId = int(idText)
badgeNumber = studentId * 10 * 7
badgeLabel = "Badge #" + str(badgeNumber)

# ------------ 
# step 4 - character codes with ord() and chr()
# ------------

firstCode = ord(initials[0])
nextLetter = chr(firstCode + 1)
secretCode = chr(ord(initials[0]) +3) + chr(ord(initials[1]) + 3)

# ------------ 
# Step 5 - Print the badge (repitition, escaape sequences, unicode)
# ------------
title = "⭐️ Class of " + yearText + "⭐️"
border = "=" *(len(program) +13)

print("\n\n")
print(border)
print(title.upper())
print(border + "\n")

print("Name:       " + fullName.upper())
print("Initials:   " + initials + " (Last letter of last name: " + lastLetter + ")")
print("Username:   " + username)
print("Program:    " + program)
print(badgeLabel)
print("Motto:      \"" + motto + "\"")
print(border)
print("Secret Code: " + secretCode + "\nCode for " + initials[0] + " is " +
    str(firstCode) + ", Next letter is " + nextLetter)
print("Saved to C:\\Baadges\\" + username + ".txt")
print("The star symbol has Unicode code " + str(ord("*")))
print("Name length: " + str(len(fullName)) + " characters (the space counts)")


print("\n\n")



