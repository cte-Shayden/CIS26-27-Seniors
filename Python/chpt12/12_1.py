actualFloor = 0 
# # if <condtitional>;
# # else: 
# # run this code
floor = int(input("Enter your floor: "))
# if floor > 13:
#     actualFloor = floor - 1
# else:
#     actualFloor = floor
# print("You are actually on floor: ", actualFloor)

print("\n\nConditional Expressions")
# value1 if condition else value2
# actualFloor = floor - 1 if floor > 13 else floor
# print("You are actually on floor: ", actualFloor)
print("You are actually on floor: ", floor - 1 if floor > 13 else floor)