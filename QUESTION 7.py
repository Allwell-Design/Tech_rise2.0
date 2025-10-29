
#   QUESTION 7
""" Write a function print_multiplication_table(number, upto=10) that:

• Takes a number and optional 'upto' parameter (default 10)
• Prints multiplication table for that number
• Format: "5 × 1 = 5"

Use a for loop with range().

Test with:
• print_multiplication_table(7)
• print_multiplication_table(3, 5) """

#SOLUTION
def print_multiplication_table (number, upto = 10):
   print (f"Multiplication Table for{number}:")
   for i in range(1, upto + 1):
    print(f"{number:2} * {1:2} = {number * i:3}")

# Test the Function
print_multiplication_table(7)
print("\n")
print_multiplication_table(3, 5)
