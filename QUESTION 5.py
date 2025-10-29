
# QUESTION 5
""" Write a program demonstrating variable scope:

1. Create a global variable 'counter' initialized to 0
2. Create function increment_counter() that increments global counter
3. Create function get_counter() that returns current counter value
4. Create function reset_counter() that resets counter to 0

Test by:
• Calling increment_counter() 5 times
• Printing counter (should be 5)
• Calling reset_counter()
• Printing counter (should be 0  """

# SOLUTION 5

# Global variable default
counter = 0

def increment_counter():
    """ Increment the global counter variable """
    global counter
    counter += 1

def get_counter():
    """  Return the current value of the global counter variable """
    return counter

def reset_counter():
    """  Reset the global counter variable to 0 """
    global counter
    counter = 0

# Testing the functions
for _ in range(5):
    increment_counter()

    print("Counter after 5 increment:", get_counter())

    reset_counter()
    print("Counter after reset:", get_counter())