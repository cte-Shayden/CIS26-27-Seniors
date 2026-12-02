### 
# chapter 11.8 - 11.11
# strings,character values, escape sequences, and unicode

# =====================
# Part 1 - String literals and length (11.8)
# =====================

print("----Part 1 - String literals and length------")

greeting = "Hello"       # double quotes
reply = 'Hi there'       # single quotes
message = 'He said "Hello"'   # single quotes let us use double quotes inside
contraction = "It's Friday"   # double quotes let us use single quotes inside

print(greeting)
print(reply)
print(message)
print(contraction)

print(len("World"))        #6
print(len("harry"))        #5

empty = ""
print(len(empty))        #0 -the empty string
print(len(" "))        #1 - a space is not empty


# =====================
# Part 2 - concatenation (+) and repetition (*) ) (11.8)
# =====================
print("\n----Part 2 - concatenation (+) and repetition (*) ------")

firstName = "Paul"
lastName = "Vile"
fullName = firstName + " " + lastName
print(fullName)

equals = "=" * 30
print(equals)

print("Echo..." * 5)
print("ab" + "cd")
print("cat" +" "+ "dog")


# =====================
# part 3 - coverting between numbers and strings (11.8)
# =====================
print("\n----Part 3 - coverting between numbers and strings ------")

agentId = 1729
name = "Agent " + str(agentId)
print(name)

team = str(49) + "ers"
print(team)

price = float("17.29")        # text ---> float
count = int("42")        # text ---> int
print (price+1)          # 18.29
print (count+135)         # 177
print(int(" 17 "))       # spaces are ignored
print(int("45") * float("1.5"))    # 67.5


print("Hwy" + " " + str(72))   # Hwy 72


print("\nWhat happens if data was stored wrong?")
# print(int("x42"))
# print(float("17x29"))


# =====================
# Part 4 - Strings and Characters: indexing (11.8)
# =====================

print("\n----Part 4: indexing ------")

# S h a y d e n
# 0 1 2 3 4 5 6
#name = input("What is your first name? ")
#first = name[0]
#second = name[1]
#last = name[len(name) - 1]
#print("First Letter: " + first + " Second Letter: " + second + " Last Letter: " + last)

#word = "Python" 
word = input("First named: ")
middle = word[len(word) // 2]
print(middle)



destination = "Eiffel Tower"
print(destination[0] + " " + destination[7])


name = "Ryan"
print(name[len(name) - 1])   #index error


# unicode examples - ctrl + command + space bar
print(chr(127930))
print(ord("⛄️"))  # ⛄️
print(chr(9733))  # ★
print(ord("⭐️"))  
      
