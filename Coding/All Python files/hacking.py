import time
import sys
import random
import os

print("Welcome to the Hacking Simulation!")
print("selection of tings that you can hack:")
print("1. ATM")
print("2. Bank")
print("3. Computer")
print("4. Phone")
print("5. WiFi")
print("6. Camera")

choice = input("Enter your choice (1-6): ")
if choice not in ['1', '2', '3', '4', '5', '6']:
    print("Invalid choice. Please select a number between 1 and 6.")
    print('Enter the right choice')

target_name = ["ATM", "Bank", "Computer", "Phone", "WiFi", "Camera"]
target = target_name[int(choice) - 1]
print("Connecting to " + target + "...")
time.sleep(1)
print("This is the use of time")
print("Establishing secure connection...")


spinner = ['|,', '/', '-', '\\']
for i in range(10):
    sys.stdout.write("\b" + spinner[i % len(spinner)])
    sys.stdout.flush()
    time.sleep(2)
print("\bConnection established.✔\n")

print("Bypassing firewall...")
for i in range(31):
    bar = '█' * i + '-' * (30 - i)
    percent = int((i / 30) * 100)
    sys.stdout.write(f'\r[{bar}] {percent}%')
    sys.stdout.flush()
    time.sleep(0.05)