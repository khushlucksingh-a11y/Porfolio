P = int(input("Enter value for P"))
R = int(input("Enter value for R"))
T = int(input("Enter value for T"))
N = int(input("Enter value for N"))

print("A = P*(1 + R/N)**(N*T)")
A = P*(1 + R/N)**(N*T)

print("The Amount is:", A)

print("CI = A - P")

CI = A - P

print("The CI is:", CI)