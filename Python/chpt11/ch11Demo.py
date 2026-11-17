# Variables, Arithmetic, and Importing Modules

# Demo 1- Variables and assignment
def demo1_variables():
    CAN_VOLUME = 0.355   # In liters
    BOTTLE_VOLUME = 2.0   # In liters

    cansPerPack = 6
    packVolume = cansPerPack * CAN_VOLUME
    print("Six-pack volume:", packVolume, "liters")
    print("Two-liter bottle:", BOTTLE_VOLUME, "liters")

demo1_variables()

# = means "is set to" or "gets"
lives = 3
print("lives at start:", lives)
lives = lives + 2    # adding 2 lives
print("After a power-up:", lives)


# Demo 3 - Operators and Precedence 11.2

print("\n\nOperators and Precedence:")
def demo3_operators():
    a = 10
    b = 4
    print("a + b / 2 =", a + b / 2)    # 12.0 (division first)
    print("(a + b) / 2 =", (a + b) / 2)  # 7.0
    print("10 - 2 - 3 =", 10 - 2 - 3) # 5 
    print("7 + 4.0 =", 7 + 4.0)  # 11.0 

    # Powers 
    print("10 * 2**3 = ", 10 * 2**3) # 80 (** before multiplication)
    print("2 ** 3 ** 2 = ", 2 ** 3 ** 2) # 512 (*** eight to left)

    # compound intrest: balance * (1 + rate) ** years
    balance = 1000
    rate = 5.0
    years = 10 
    future = balance * (1 + rate / 100) ** 10
    print("Future value: ", future)

demo3_operators()


# demo 4 - Floor division and modulus
print("\n\nFloor division and modulus:")

def demo4_floor_and_mod():
    print("17 / 5 =", 17 / 5)   # 3.4
    print("17 // 5 =", 17 // 5) # 3 
    print("17 % 5 =", 17 % 5)   # 2 

    screenMinutes = 437
    screenHours = screenMinutes // 60
    screenMinutes = screenMinutes % 60
    print("Screen time:", screenHours, "hours and", screenMinutes, "minutes")



demo4_floor_and_mod()




import math
radius = math.sqrt(50)
print(round(math.pi * radius ** 2, 2))

from math import *
radius = sqrt(50)
print(round(pi * radius ** 2, 2))


    