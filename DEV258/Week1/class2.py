import math


# Map function
students = [("Alice", 85), ("Bob", 90), ("Charlie", 78), ("David", 92)]

students = list(map(lambda x: x[1], students))
print(students)


# Filter function
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

def f(x):
    return x % 3 == 0 or x % 5 == 0

filtered_numbers = list(filter(f, numbers))
print(filtered_numbers)

# Reduce function

student_data = [
    dict(id=0, credits=dict(math=9, english=8, science=7)),
    dict(id=1, credits=dict(math=9, english=8, science=7)),
    dict(id=2, credits=dict(math=9, english=8, science=7)),
    dict(id=3, credits=dict(math=9, english=8, science=7)),
]

# List comprehension: a quick way to create lists

square = []

for i in range(10):
    square.append(i * i)

squares_comp = [i * i for i in range(10)]  # List comprehension

# Given a list of numbers, create a list with abs value of all the elements

listNumbers = [2,5,-5,0,12,5,-3,40, 0, -13]
absList = [abs (n) for n in listNumbers]
# [2,5,5,0,12,5,3,40,0,13]

# Create a list of tuples of the form (n, n2,n3) for all integers up to 5

listTuples = [ (n, n*n, n ** 3) for n in range (5) ]
# [ (0, 0, 0) , (1,1,1) , (2,4, 8) , (3,9,27), (4,16,64) , (5,25,125) ]


# Example 4: Create all Pythogorean triples with sides <= 10. (a,b,c)
# is a Pythogorean triple of integers if a^2 + bA2 == c^2.
# Hint:
# Use nested list comprehensions to get all combinations of a and b (both < 10)
# creating tuple of the form (a,b,sqrt(a*a + b*b)).
# Add an if clause and use is_integer() function in the if clause to select only tuples
# where the third number is an integer.
# [ (3, 4, 5), (6, 8, 10)]

# Check out listComprehension-examples.py for solutions.

# If the optional initializer is present, it is placed before the items of the iterable in the
# calculation.
from functools import reduce

print (reduce (lambda x, y: x+y, [1,2,3],00) )
#prints 16 = (((10 + 1) + 2) + 3)
# Optional initializer serves as a default when the iterable is empty.

print (reduce (lambda x, y: x+y, [] ,10) )
#prints 10
# If initializer is not given and iterable contains only one item, the first item is returned.

print (reduce (lambda x, y: x+y, [23]) )
#prints 23