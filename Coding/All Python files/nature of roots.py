a = int(input("Enter value of a: "))
b = int(input("Enter value of b: "))
c = int(input("Enter value of c: "))

d = b*b - 4*a*c
print("The value of d is", d)
if d > 0:
    print("The equation has two real roots.")
elif d == 0:
    print("The equation has one real root.")
else:
    print("The equation has no real roots.")