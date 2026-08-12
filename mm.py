from cs50 import get_int
y = input("Do you agree??  ").lower()
if y in ["y","yes"]:
    print("You agreed")
elif y in ["n","no"]:
    print("You disagreed")

