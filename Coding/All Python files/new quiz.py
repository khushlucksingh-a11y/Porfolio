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
if level not in ['1', '2', '3']:
    print('Invalid choice. Please select a number between 1 and 3.')
    print('Enter the right choice')
    exit()
if level == '1':
    print("Here are the rules for Easy level:")
    print('1.You have selected Easy level.')
    print('2.You will be asked 5 questions.')
    print('3.You will get 1 point for each correct answer.')
    print('4.You will get 0 points for each wrong answer.')
    print('5.You will get 0 points for each skipped question.')

questions = input("1. What is the primary purpose of a Constitution? (a) To define the country's geography (b) To list all citizens' names (c) To establish fundamental principles and laws of a nation (d) To create a national anthem")
print("Checking answer")
for i in range(31):
    bar = '█' * i + '-' * (30 - i)
    percent = int((i / 30) * 100)
    sys.stdout.write(f'\r[{bar}] {percent}%')
    sys.stdout.flush()
    time.sleep(0.05)
if questions == 'c':
    print('Correct answer!✔')
    score +=1
else:
    print('Wrong answer!❌')
    print('The correct answer is (c) To establish fundamental principles and laws of a nation.')
question = input("2. Constitution provides for some ¬¬¬¬¬¬¬¬¬_________ to allow coordination in the society. (a) Principals (b) Basic Rules (c) Fundamental Rights (d) Fundamental Duties")
print("Checking answer")
for i in range(31):
    bar = '█' * i + '-' * (30 - i)
    percent = int((i / 30) * 100)
    sys.stdout.write(f'\r[{bar}] {percent}%')
    sys.stdout.flush()
    time.sleep(0.05)
if question == 'b':
    print('Correct answer!✔')
    score +=1
else:
    print('Wrong answer!❌')
    print('The correct answer is (b) Basic Rules.')
question = input("3. A constitution is a body of __________ according to which a state is governed. (a) Fundamental Principals (b) Principles (c) Rules (d) Regulations")
print("Checking answer")
for i in range(31):
    bar = '█' * i + '-' * (30 - i)
    percent = int((i / 30) * 100)
    sys.stdout.write(f'\r[{bar}] {percent}%')
    sys.stdout.flush()
    time.sleep(0.05)
if question == 'a':
    print('Correct answer!✔')
    score +=1
else:
    print('Wrong answer!❌')
    print('The correct answer is (a) Fundamental Principals.')
question = input("4.India aspires to be a society that is free of ________________. (a) Discrimination (b) Inequality (c) Poverty (d) All of the above")
print("Checking answer")
for i in range(31):
    bar = '█' * i + '-' * (30 - i)
    percent = int((i / 30) * 100)
    sys.stdout.write(f'\r[{bar}] {percent}%')
    sys.stdout.flush()
    time.sleep(0.05)
if question == 'd':
    print('Correct answer!✔')
    score +=1
else:
    print('Wrong answer!❌')
    print('The correct answer is (d) All of the above.')
question = input("5. The Constitution of India was adopted on ________________. (a) 26th January 1950 (b) 15th August 1947 (c) 26th November 1949 (d) 2nd October 1950")
print("Checking answer")
for i in range(31):
    bar = '█' * i + '-' * (30 - i)
    percent = int((i / 30) * 100)
    sys.stdout.write(f'\r[{bar}] {percent}%')
    sys.stdout.flush()
    time.sleep(0.05)
if question == 'c':
    print('Correct answer!✔')
    score +=1
else:
    print('Wrong answer!❌')
    print('The correct answer is (c) 26th November 1949.')
question = input("6. The Constitution of India is the longest written constitution in the world. (a) True (b) False")
print("Checking answer")
for i in range(31):
    bar = '█' * i + '-' * (30 - i)
    percent = int((i / 30) * 100)
    sys.stdout.write(f'\r[{bar}] {percent}%')
    sys.stdout.flush()
    time.sleep(0.05)
if question == 'a':
    print('Correct answer!✔')
    score +=1
else:
    print('Wrong answer!❌')
    print('The correct answer is (a) True.')
print('Your score is:', score)
print("Thank you for playing the Quiz Game! 🎉")
exit()
if level == '2':
    print("Here are the rules for Medium level:")
    print('1.You have selected Easy level.')
    print('2.You will be asked 5 questions.')
    print('3.You will get 1 point for each correct answer.')
    print('4.You will get 0 points for each wrong answer.')
    print('5.You will get 0 points for each skipped question.')
questions = input("1. The Constitution of India was adopted on _____________. (a) 26th January 1950 (b) 15th August 1947 (c) 26th November 1950 (d) 2nd October 1950")
print("Checking answer")
for i in range(31):
    bar = '█' * i + '-' * (30 - i)
    percent = int((i / 30) * 100)
    sys.stdout.write(f'\r[{bar}] {percent}%')
    sys.stdout.flush()
    time.sleep(0.05)
if questions == 'c':
    print('Correct answer!✔')
    score +=1
else:
    print('Wrong answer!❌')
    print('The correct answer is (c) 26th November 1949.')
question = input("2. The Constitution of India is the supreme law of the land. (a) True (b) False")
print("Checking answer")
for i in range(31):
    bar = '█' * i + '-' * (30 - i)
    percent = int((i / 30) * 100)
    sys.stdout.write(f'\r[{bar}] {percent}%')
    sys.stdout.flush()
    time.sleep(0.05)
if question == 'a':
    print('Correct answer!✔')
    score +=1
else:
    print('Wrong answer!❌')
    print('The correct answer is (a) True.')
question = input("3. The Constitution of India provides for a _____________. (a) Unitary system of government (b) Federal system of government (c) Monarchy (d) Dictatorship")
print("Checking answer")
for i in range(31):
    bar = '█' * i + '-' * (30 - i)
    percent = int((i / 30) * 100)
    sys.stdout.write(f'\r[{bar}] {percent}%')
    sys.stdout.flush()
    time.sleep(0.05)
if question == 'b':
    print('Correct answer!✔')
    score +=1
else:
    print('Wrong answer!❌')
    print('The correct answer is (b) Federal system of government.')
question = input("4. The Constitution of India provides for a _____________. (a) Unitary system of government (b) Federal system of government (c) Monarchy (d) Dictatorship")
print("Checking answer")
for i in range(31):
    bar = '█' * i + '-' * (30 - i)
    percent = int((i / 30) * 100)
    sys.stdout.write(f'\r[{bar}] {percent}%')
    sys.stdout.flush()
    time.sleep(0.05)
if question == 'b':
    print('Correct answer!✔')
    score +=1
else:
    print('Wrong answer!❌')
    print('The correct answer is (b) Federal system of government.')
question = input("5. The Constitution of India provides for a _____________. (a) Unitary system of government (b) Federal system of government (c) Monarchy (d) Dictatorship")
print("Checking answer")
for i in range(31):
    bar = '█' * i + '-' * (30 - i)
    percent = int((i / 30) * 100)
    sys.stdout.write(f'\r[{bar}] {percent}%')
    sys.stdout.flush()
    time.sleep(0.05)
if question == 'b':
    print('Correct answer!✔')
    score +=1
else:
    print('Wrong answer!❌')
    print('The correct answer is (b) Federal system of government.')
score = print('Your score is:', score)
print("Thank you for playing the Quiz Game! 🎉")
exit()
if level == '3':
    print("Here are the rules for Hard level:")
    print('1.You have selected Easy level.')
    print('2.You will be asked 5 questions.')
    print('3.You will get 1 point for each correct answer.')
    print('4.You will get 0 points for each wrong answer.')
    print('5.You will get 0 points for each skipped question.')
questions = input("1. The Constitution of India was adopted on _____________. (a) 26th January 1950 (b) 15th August 1947 (c) 26th November 1950 (d) 2nd October 1950")
print("Checking answer")
for i in range(31):
    bar = '█' * i + '-' * (30 - i)
    percent = int((i / 30) * 100)
    sys.stdout.write(f'\r[{bar}] {percent}%')
    sys.stdout.flush()
    time.sleep(0.05)
if questions == 'c':
    print('Correct answer!✔')
    score +=1
else:
    print('Wrong answer!❌')
    print('The correct answer is (c) 26th November 1949.')
question = input("2. The Constitution of India is the supreme law of the land. (a) True (b) False")
print("Checking answer")
for i in range(31):
    bar = '█' * i + '-' * (30 - i)
    percent = int((i / 30) * 100)
    sys.stdout.write(f'\r[{bar}] {percent}%')
    sys.stdout.flush()
    time.sleep(0.05)
if question == 'a':
    print('Correct answer!✔')
    score +=1
else:
    print('Wrong answer!❌')
    print('The correct answer is (a) True.')
question = input("3. The Constitution of India provides for a _____________. (a) Unitary system of government (b) Federal system of government (c) Monarchy (d) Dictatorship")
print("Checking answer")
for i in range(31):
    bar = '█' * i + '-' * (30 - i)
    percent = int((i / 30) * 100)
    sys.stdout.write(f'\r[{bar}] {percent}%')
    sys.stdout.flush()
    time.sleep(0.05)
if question == 'b':
    print('Correct answer!✔')
    score +=1
else:
    print('Wrong answer!❌')
    print('The correct answer is (b) Federal system of government.')
question = input("4. The Constitution of India provides for a _____________. (a) Unitary system of government (b) Federal system of government (c) Monarchy (d) Dictatorship")
print("Checking answer")
for i in range(31):
    bar = '█' * i + '-' * (30 - i)
    percent = int((i / 30) * 100)
    sys.stdout.write(f'\r[{bar}] {percent}%')
    sys.stdout.flush()
    time.sleep(0.05)
if question == 'b':
    print('Correct answer!✔')
    score +=1
else:
    print('Wrong answer!❌')
    print('The correct answer is (b) Federal system of government.')
question = input("5. The Constitution of India provides for a _____________. (a) Unitary system of government (b) Federal system of government (c) Monarchy (d) Dictatorship")
print("Checking answer")
for i in range(31):
    bar = '█' * i + '-' * (30 - i)
    percent = int((i / 30) * 100)
    sys.stdout.write(f'\r[{bar}] {percent}%')
    sys.stdout.flush()
    time.sleep(0.05)
if question == 'b':
    print('Correct answer!✔')
    score +=1
else:
    print('Wrong answer!❌')
    print('The correct answer is (b) Federal system of government.')
print('Your score is:', score)
print("Thank you for playing the Quiz Game! 🎉")
exit()