#To creat a list of numbers from 1 to 10
# using list comprehension
numbers = [i for i in range(1, 11)]
print("List of numbers from 1 to 10:", numbers)
# using a for loop
numbers = []
for i in range(1, 11):
    numbers.append(i)
print("List of numbers from 1 to 10:", numbers)
# using the list() function
numbers = list(range(1, 11))
print("List of numbers from 1 to 10:", numbers)
# using the map() function
numbers = list(map(str, range(1, 11)))
print("List of numbers from 1 to 10:", numbers)
# using the filter() function
numbers = list(filter(lambda x: x % 2 == 0, range(1, 11)))
print("List of even numbers from 1 to 10:", numbers)
# using the reduce() function
from functools import reduce
numbers = reduce(lambda x, y: x + y, range(1, 11))
print("Sum of numbers from 1 to 10:", numbers)
# using the zip() function
numbers = list(zip(range(1, 11), range(1, 11)))
print("List of numbers from 1 to 10:", numbers)
# using the enumerate() function
numbers = list(enumerate(range(1, 11)))

print("List of numbers from 1 to 10:", numbers)
