
# QUESTION 8
"""  Write a function is_prime(number) that:

• Uses a while loop to check if number is prime
• Returns True if prime, False otherwise
• A prime number is only divisible by 1 and itself

Then write find_primes(start, end) that:
• Finds all prime numbers between start and end
• Returns them as a list

Test: find_primes(1, 20) should return [2, 3, 5, 7, 11, 13, 17, 19] """

# SOLUTION

def is_prime(number):
    """ Check if a number is prime"""
    if number < 2:
        return False
    divisor = 2
    while divisor * divisor <= number:
        if number % divisor == 0:
             return False
        divisor += 1
    return True

def find_primes(start, end):
    """ Find all prime numbers between start and end"""
    prime_numbers = [num for num in range(start, end + 1) if is_prime(num)]
    return prime_numbers

# test the function
print(find_primes(1, 20))