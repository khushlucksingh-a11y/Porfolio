L = float(input("Enter the length of the rectangle: "))
B = float(input("Enter the breadth of the rectangle: "))

print("1 For area")
print("2 For perimeter")
print("3 For table of product of length and breadth")

choice = input("Enter your choice {1, 2 or 3}: ")

if choice == '1':
    area = L * B
    print("Area of the rectangle is", area)
elif choice == '2':
    perimeter = 2 * (L + B)
    print("Perimeter of the rectangle is", perimeter)
elif choice == '3':
    product = L * B
    print(f"Multiplication Table of {product}:")
    for i in range(1, 11):
        print(f"{product} x {i} = {product * i}")
else:
    print("Invalid choice")
    restart = input("Do you want to restart the program? (yes/no): ")
    if restart.lower() == 'yes':
        # Restart the program
        exec(open(__file__).read())
    else:
        print("Exiting the program.")
