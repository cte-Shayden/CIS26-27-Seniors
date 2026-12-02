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


    # convert a video lenngth in seconds to minutes and seconds
    videoLength = 754
    minutes = videoLength // 60
    seconds = videoLength % 60
    print("Video length:", minutes, "min", seconds, "sec")

    # digit tricks
    n = 2026
    print("Last digit:", n % 10 ) # 6
    print("without last digit:", n // 10) # 202
    print("Even? remainder is:", n % 2) # 0



demo4_floor_and_mod()



# demo 5 - built-in functions 
print("\n\nBuilt-in functions:")
def demo5_built_in():
    from math import sqrt, pi

    # built in functions: no import needed
    print("abs(-42) =", abs(-42)) # 42
    print("round(3.14159) =", round(3.14159)) # 3 
    print("round(3.14159, 3) =", round(3.14159, 3)) # 3.142
    print("52, 64, 37, 89, 34 =", max(52, 64, 37, 89, 34)) # 89
    print("52, 64, 37, 89, 34 =", min(52, 64, 37, 89, 34)) # 34


    # math module functions: must be imported
    a = 3
    b = 4
    hypotenuse = sqrt(a**2 + b**2)
    print("Hypotenuse:", hypotenuse) # 5.0

    print("\n\nFind the area of a circle.")
    radius = 2.5
    area = pi * radius ** 2
    print("Circle area:", round(area, 2))

    print("\n\nRoundoff error: binary cannot store 4.35 exactly")
    price = 4.35
    quantity = 100
    total = price * quantity
    print("Total:", total) 
    print("rounded:", round(total, 2)) 





    