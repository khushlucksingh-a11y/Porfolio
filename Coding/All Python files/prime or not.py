def is_prime(num):
    if num <= 1:
        return False
    if num == 2:
        return True  # 2 is the only even prime number
    if num % 2 == 0:
        return False
    for i in range(3, int(num ** 0.5) + 1, 2):
        if num % i == 0:
            return False
    return True

# Get user input
try:
    number = int(input("Enter a number: "))
    if is_prime(number):
        print(f"{number} is a Prime Number ✅")
    else:
        print(f"{number} is NOT a Prime Number ❌")
except ValueError:
    print("Invalid input. Please enter a valid integer.")
