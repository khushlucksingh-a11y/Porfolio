import time
import sys
import random
import os
score = 0 
print('Welcome to the Quiz Game!')
print("Here are some rules for the game:")
print('1.You will be asked a series of questions.')
print('2.For each question, you will have 4 options to choose from.')
print('3.You will get 1 point for each correct answer.')
print("First tell me at which level you want to play")
print('1. Easy')
print('2. Medium')
print('3. Hard')
level = input('Enter your choice (1-3): ')
if level == '1':
    print('You have chosen Easy level.')
    time.sleep(1)
    print('Loading rules...')
    time.sleep(2)
    print("Here are the rules for Easy level:")
    print('1.You have selected Easy level.')
    print('2.You will be asked 5 questions.')
    print('3.You will get 1 point for each correct answer.')
    print('4.You will get 0 points for each wrong answer.')
    print('5.You will get 0 points for each skipped question.')

question = input('Do you want to play the quiz? (yes/no): ')
if question.lower() == 'yes':
    print('Great! Let\'s start the quiz.')
    time.sleep(1)
    print('Loading questions...')
    time.sleep(2)

question = bool(input("Indian contitution is the longest constitution in the world? (True/False): "))
for i in range(31):
    bar = '█' * i + '-' * (30 - i)
    percent = int((i / 30) * 100)
    sys.stdout.write(f'\r[{bar}] {percent}%')
    sys.stdout.flush()
    time.sleep(0.05)
if question == True:
    print('Correct!')
    score += 1
else:
    print('Wrong! The correct answer is True.')
    score -= 1
question = bool(input("The capital of India is New Delhi? (True/False): "))
for i in range(31):
    bar = '█' * i + '-' * (30 - i)
    percent = int((i / 30) * 100)
    sys.stdout.write(f'\r[{bar}] {percent}%')
    sys.stdout.flush()
    time.sleep(0.05)
if question == True:
    print('Correct!')
    score += 1
else:
    print('Wrong! The correct answer is True.')
    score -= 1
question = bool(input("The capital of India is Mumbai? (True/False): "))
for i in range(31):
    bar = '█' * i + '-' * (30 - i)
    percent = int((i / 30) * 100)
    sys.stdout.write(f'\r[{bar}] {percent}%')
    sys.stdout.flush()
    time.sleep(0.05)
if question == False:
    print('Correct!')
    score += 1
else:
    print('Wrong! The correct answer is False.')
    score -= 1

question = bool(input("Indian content is the smallest continent in the world? (True/False): "))
for i in range(31):
    bar = '█' * i + '-' * (30 - i)
    percent = int((i / 30) * 100)
    sys.stdout.write(f'\r[{bar}] {percent}%')
    sys.stdout.flush()
    time.sleep(0.05)
if question == False:
    print('Correct!')
    score += 1
else:
    print('Wrong! The correct answer is False.')
    score -= 1
question = bool(input("India is the largest country in the world? (True/False): "))
for i in range(31):
    bar = '█' * i + '-' * (30 - i)
    percent = int((i / 30) * 100)
    sys.stdout.write(f'\r[{bar}] {percent}%')
    sys.stdout.flush()
    time.sleep(0.05)
if question == False:
    print('Correct!')
    score += 1
else:
    print('Wrong! The correct answer is False.')
    score -= 1
print('Loading results...')
time.sleep(2)
print('Your score is:', score)
if score >= 3:
    print('Congratulations! You have passed the quiz.')
else:
    print('Sorry! You have failed the quiz.')
print('Thank you for playing the quiz game!')
print('Exiting the game...')
time.sleep(2)
if level == '2':
    print('You have chosen Medium level.')
    time.sleep(1)
    print('Loading rules...')
    time.sleep(2)
    print("Here are the rules for Medium level:")
    print('1.You have selected Medium level.')
    print('2.You will be asked 5 questions.')
    print('3.You will get 1 point for each correct answer.')
    print('4.You will get 0 points for each wrong answer.')
    print('5.You will get 0 points for each skipped question.')
question = input('Do you want to play the quiz? (yes/no): ')
if question.lower() == 'yes':
    print('Great! Let\'s start the quiz.')
    time.sleep(1)
    print('Loading questions...')
    time.sleep(2)
question = bool(input("Indian contitution is the longest constitution in the world? (True/False): "))
for i in range(31):
    bar = '█' * i + '-' * (30 - i)
    percent = int((i / 30) * 100)
    sys.stdout.write(f'\r[{bar}] {percent}%')
    sys.stdout.flush()
    time.sleep(0.05)
if question == True:
    print('Correct!')
    score += 1
else:
    print('Wrong! The correct answer is True.')
    score -= 1
question = bool(input("The capital of India is New Delhi? (True/False): "))
for i in range(31):
    bar = '█' * i + '-' * (30 - i)
    percent = int((i / 30) * 100)
    sys.stdout.write(f'\r[{bar}] {percent}%')
    sys.stdout.flush()
    time.sleep(0.05)
if question == True:
    print('Correct!')
    score += 1
else:
    print('Wrong! The correct answer is True.')
    score -= 1
question = bool(input("The capital of India is Mumbai? (True/False): "))
for i in range(31):
    bar = '█' * i + '-' * (30 - i)
    percent = int((i / 30) * 100)
    sys.stdout.write(f'\r[{bar}] {percent}%')
    sys.stdout.flush()
    time.sleep(0.05)
if question == False:
    print('Correct!')
    score += 1
else:
    print('Wrong! The correct answer is False.')
    score -= 1
question = bool(input("Indian content is the smallest continent in the world? (True/False): "))
for i in range(31):
    bar = '█' * i + '-' * (30 - i)
    percent = int((i / 30) * 100)
    sys.stdout.write(f'\r[{bar}] {percent}%')
    sys.stdout.flush()
    time.sleep(0.05)
if question == False:
    print('Correct!')
    score += 1
else:
    print('Wrong! The correct answer is False.')
    score -= 1
question = bool(input("India is the largest country in the world? (True/False): "))
for i in range(31):
    bar = '█' * i + '-' * (30 - i)
    percent = int((i / 30) * 100)
    sys.stdout.write(f'\r[{bar}] {percent}%')
    sys.stdout.flush()
    time.sleep(0.05)
if question == False:
    print('Correct!')
    score += 1
else:
    print('Wrong! The correct answer is False.')
    score -= 1
print('Loading results...')
time.sleep(2)
print('Your score is:', score)
if score >= 3:
    print('Congratulations! You have passed the quiz.')
else:
    print('Sorry! You have failed the quiz.')
print('Thank you for playing the quiz game!')
print('Exiting the game...')
time.sleep(2)
if level == '3':
    print('You have chosen Hard level.')
    time.sleep(1)
    print('Loading rules...')
    time.sleep(2)
    print("Here are the rules for Hard level:")
    print('1.You have selected Hard level.')
    print('2.You will be asked 5 questions.')
    print('3.You will get 1 point for each correct answer.')
    print('4.You will get 0 points for each wrong answer.')
    print('5.You will get 0 points for each skipped question.')
question = input('Do you want to play the quiz? (yes/no): ')
if question.lower() == 'yes':
    print('Great! Let\'s start the quiz.')
    time.sleep(1)
    print('Loading questions...')
    time.sleep(2)
question = bool(input("Indian contitution is the longest constitution in the world? (True/False): "))
for i in range(31):
    bar = '█' * i + '-' * (30 - i)
    percent = int((i / 30) * 100)
    sys.stdout.write(f'\r[{bar}] {percent}%')
    sys.stdout.flush()
    time.sleep(0.05)
if question == True:
    print('Correct!')
    score += 1
else:
    print('Wrong! The correct answer is True.')
    score -= 1
question = bool(input("The capital of India is New Delhi? (True/False): "))
for i in range(31):
    bar = '█' * i + '-' * (30 - i)
    percent = int((i / 30) * 100)
    sys.stdout.write(f'\r[{bar}] {percent}%')
    sys.stdout.flush()
    time.sleep(0.05)
if question == True:
    print('Correct!')
    score += 1
else:
    print('Wrong! The correct answer is True.')
    score -= 1
question = bool(input("The capital of India is Mumbai? (True/False): "))
for i in range(31):
    bar = '█' * i + '-' * (30 - i)
    percent = int((i / 30) * 100)
    sys.stdout.write(f'\r[{bar}] {percent}%')
    sys.stdout.flush()
    time.sleep(0.05)
if question == False:
    print('Correct!')
    score += 1
else:
    print('Wrong! The correct answer is False.')
    score -= 1
question = bool(input("Indian content is the smallest continent in the world? (True/False): "))
for i in range(31):
    bar = '█' * i + '-' * (30 - i)
    percent = int((i / 30) * 100)
    sys.stdout.write(f'\r[{bar}] {percent}%')
    sys.stdout.flush()
    time.sleep(0.05)
if question == False:
    print('Correct!')
    score += 1
else:
    print('Wrong! The correct answer is False.')
    score -= 1
question = bool(input("India is the largest country in the world? (True/False): "))
for i in range(31):
    bar = '█' * i + '-' * (30 - i)
    percent = int((i / 30) * 100)
    sys.stdout.write(f'\r[{bar}] {percent}%')
    sys.stdout.flush()
    time.sleep(0.05)
if question == False:
    print('Correct!')
    score += 1
else:
    print('Wrong! The correct answer is False.')
    score -= 1
print('Loading results...')
time.sleep(2)
print('Your score is:', score)
if score >= 3:
    print('Congratulations! You have passed the quiz.')
else:
    print('Sorry! You have failed the quiz.')
print('Thank you for playing the quiz game!')
print('Exiting the game...')
time.sleep(2)

