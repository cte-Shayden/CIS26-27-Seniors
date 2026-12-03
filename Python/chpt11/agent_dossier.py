## Task 1 - Header comment
## Shayden Sloan
## December 3, 2026
## This program builds a top-secret dossier for an agent.


# ------------
# Step 2 - Store the data that we need
# ------------
agentFirst = "Cranjis"
agentLast = "McBasketball"
agentNumber = 42069
clearanceText = " 1 "
missionCity = "Retail Row"
missionNote = "Meet the contact in Retail Row at midnight. Retail Row is the drop spot."
symbol = "⚡"

# ------------
# Step 3 - Make the banner
# ------------
title = "TOP SECRET AGENT DOSSIER"
border = "#" * (len(title) + 4)

print(border)
print("# " + title + " #")
print(border)

# ------------
# Step 4 - Build the codename and email
# ------------
fullName = agentFirst + " " + agentLast
codename = agentLast.upper() + "-" + str(agentNumber)
email = (agentFirst + "." + agentLast).lower() + "@agency.gov"

print("Agent: " + fullName)
print("Codename: " + codename)
print("Email: " + email)

# ------------
# Step 5 - Use indexing to find parts of the agent's name
# ------------
initials = agentFirst[0] + agentLast[0]
lastLetter = agentLast[len(agentLast) - 1]
middleCharacter = codename[len(codename) // 2]

print("Initials: " + initials)
print("Last letter of last name: " + lastLetter)
print("Middle character of codename: " + middleCharacter)

# ------------
# Step 6 - turn clearance into number
# ------------
clearanceLevel = int(clearanceText)
nextLevel = clearanceLevel + 1

print("Clearance: level " + str(clearanceLevel) + " (next level: " + str(nextLevel) + ")")

# ------------
# Step 7 - Encrypt the initials
# ------------
firstInitialCode = ord(initials[0])
secondInitialCode = ord(initials[1])
encryptedInitials = chr(firstInitialCode + 1) + chr(secondInitialCode + 1)

print("Initial codes: " + str(firstInitialCode) + " " + str(secondInitialCode))
print("Encrypted initials: " + encryptedInitials)

# ------------
# Step 8 - Redact the mission city
# ------------
redactedMission = missionNote.replace(missionCity, "[REDACTED]")

print("Mission: " + redactedMission)

# ------------
# Step 9 - Print handler and file information
# ------------
print("Handler says: \"Trust no one.\"")
print("File: C:\\Agency\\Dossiers\\" + codename + ".txt")
print("Status: ACTIVE\nReview: PENDING")

# ------------
# Step 10 - Print the Unicode symbol and finish the dossier
# ------------
print(symbol + " Classified " + symbol + " (symbol code: " + str(ord(symbol)) + ")")
print(border)