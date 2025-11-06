# Day1 - 30 Days of Python Challenge

# Basic Arithmetic Operations in Python
print(2+3)      # addition(+)
print(5-2)      # subtraction(-)
print(4*3)      # multiplication(*)
print(8/4)      # division(/)
print(7**3)     # exponential(**)
print(10%3)     # modulus(%)
print(10//3)    # floor division(//)

#Checking Data Types
print(type(10))                             # Int
print(type(9.8))                            # Float
print(type(1 + 1j))                         # Complex
print(type('Hello'))                        # String
print(type([1, 2, 3]))                      # List
print(type({'name': 'Alice', 'age': 25}))   # Dictionary
print(type((1, 2)))                         # Tuple
print(type({1, 2, 3}))                      # Set

'''
This is the homework for Day 1 of 30 Days of Python Challenge
1. Check the python version you are using

2. Do the following operations. The operands are 3 and 4.
    - addition(+)
    - subtraction(-)
    - multiplication(*)
    - modulus(%)
    - division(/)
    - exponential(**)
    - floor division operator(//)

3. Write strings on the python interactive shell. The strings are the following:
    - Your name
    - Your family name
    - Your country
    - I am enjoying 30 days of python

4. Check the data types of the following data:
    - 10
    - 9.8
    - 3.14
    - 4 - 4j
    - ['Asabeneh', 'Python', 'Finland']
    - Your name
    - Your family name
    - Your country
'''

# Homework Solutions
#1
print('\nHomework Day 1 Question 1 Solution')
print('to check Python version you open your terminal or command prompt and type: python --version or python -V')
#2
x = 3
y = 4
print('\nSolutions for Homework Day 1 Question 2')
print(x + y)      # addition(+)
print(x - y)      # subtraction(-) 
print(x * y)      # multiplication(*)
print(x % y)      # modulus(%)
print(x / y)      # division(/)
print(x ** y)     # exponential(**)
print(x // y)     # floor division operator(//)

#3
print('\nSolutions for Homework Day 1 Question 3')
print('My Name is Israel')
print('My Family Name is Montelongo')
print('I was born in Mexico but I live in the United States')
print('I am enjoying 30 days of python')

#4
print('\nSolutions for Homework Day 1 Question 4')
print(type(10))                             # Int
print(type(9.8))                            # Float
print(type(3.14))                           # Float
print(type(4 - 4j))                         # Complex
print(type(['Asabeneh', 'Python', 'Finland']))  # List
print(type('My Name is Israel'))            # String
print(type('My Family Name is Montelongo')) # String
print(type('I was born in Mexico but I live in the United States')) # String

'''
This is the last challenge of Day 1
     - Write an example for different Python data types such as Number (Integer, Float, Complex), String, Boolean, List, Tuple, Set and Dictionary.
    
    - Find an Euclidian distance between (2, 3) and (10, 8) 
'''
# Solutions for the last challenge of Day 1
print('\nSolutions for the last challenge of Day 1')
print("""
The different Python data types examples are:
    - Numbers: Integer: 10, Float: 9.8, Complex: 1 + 2j
    - String is a collection of one or more characters under single or double quotes: 'Hello, World!'
    - Boolean: True or False
   -  List is an ordered collection that allows storage of different data type items: [1, 2, 3, 4, 5] or ['apple', 3, False]
    - Tuple is an ordered collection of items which is immutable: (1, 2, 3)
    - Set is an unordered collection of unique items: {1, 2, 3} or {True, False, True}
    - Dictionary is a collection of key-value pairs: {'name': 'Alice', 'age': 25}
      """)

print('\nFinding the Euclidian distance between (2, 3) and (10, 8)')
print('Euclidian Distance Formula: d = sqrt((x2 - x1)^2 + (y2 - y1)^2)')
x1, y1 = 2, 3
x2, y2 = 10, 8
import math
distance = math.sqrt((10-2)**2 + (8-3)**2)
print('Calculating the distance...')
print(distance)