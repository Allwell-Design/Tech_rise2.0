# Question 2
"""   Create a module with these functions:

1. calculate_mean(numbers) - returns average
2. calculate_median(numbers) - returns median
3. calculate_range(numbers) - returns max - min
4. calculate_sum(numbers) - returns sum of all numbers

Test with: [10, 20, 30, 40, 50]
Expected: mean=30, median=30, range=40, sum=150  """

# SOLUTION

import statistics
def calculate_mean(numbers):
    """Return the mean (average) of a list of numbers"""
    return sum(numbers) / len(numbers)

def calculate_median(numbers):
    """Return the median of a list of numbers"""
    numbers.sort()
    n = len(numbers)
    if n % 2 == 0:
        median = (numbers[n//2 - 1] + numbers[n//2])/2
    else:
        median = numbers[n//2]
    return median
    
def calculate_range(numbers):
        """Return the range (max-min) of a list of numbers"""
        return max(numbers) - min(numbers)
    
def calculate_sum(numbers):
        """Return the sum of a list of numbers"""
        return sum(numbers)
    
# Usage:
import statistics
numbers = [10, 20, 30, 40, 50]
print(f"mean:{calculate_mean(numbers)}")
print(f"median:{calculate_median(numbers)}")
print(f"range:{calculate_range(numbers)}")
print(f"sum:{calculate_sum(numbers)}")      