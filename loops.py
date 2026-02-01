# prints numbers 1-5, change range() to print more
for i in range(1, 6):
    print(f"Number: {i}")

# let user choose the range
n = int(input("Enter a number: "))
choice = input("Do you want to check if it's even? (yes/no): ").lower()
if choice == "yes":
    if n % 2 == 0:
        print(n, "is even")
    else:
        print(n, "is not even")
else:
    print("Okay, maybe next time!")

