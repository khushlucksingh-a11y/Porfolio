import time

def countdown(t):
    while t:
        mins, secs = divmod(t, 60)
        timer = '{:02d}:{:02d}'.format(mins, secs)
        print(timer, end='\r')  # Overwrite the line each second
        time.sleep(1)
        t -= 1

    print("Time's up!")

try:
    t = int(input("Enter the time in seconds: "))
    countdown(t)
except ValueError:
    print("Invalid input. Please enter an integer.")
