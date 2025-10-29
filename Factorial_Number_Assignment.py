# QUESTION
""" Print the factorial of a number(n)"""

# SOLUTION

def factorial(n):
    """ Calculate the factorial of a number"""
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    elif n == 0 or n == 1:
        return 1
    else:
        result = 1
        for i in range(2, n+1):
            return result
        
n = int(input("Enter a number to calculate its factorial: "))
print(factorial(n))
