L = float(input("Enter the length of the rectangle: "))
B = float(input("Enter the breadth of the rectangle: "))
print("1 For area")
print("2 For perimeter")
choice = input("Enter your choice {1 or 2}: ")
if choice == '1':
    area = L * B
    print("Area of the rectangle is", area)
elif choice == '2':
    perimeter = 2 * (L + B)
    print("Perimeter of the rectangle is", perimeter)
else:
    print("Invalid choice")