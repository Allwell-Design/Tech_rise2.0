
# QUESTION 9
                    # RIGHT ANGLE TRIANGLE
"""print_right_triangle(rows) - prints right triangle of stars
   Example (rows=4): """

# SOLUTION 

def print_right_triangle(rows):
    """ Right angled triangle pattern using * """
    for i in range(1, rows + 1):  # Outer loop rows
      for j in range(i): # Inner loop rows
            print("*", end="")
      print()   # New line after each row


print("print_right_triangle:")
print_right_triangle(4) 

                 # CENTERED PYRAMID

"""print_pyramid(rows) - prints centered pyramid
   Example (rows=3):"""

# SOLUTION
              # METHOD 1
def print_pyramid(rows):
    """print centered pyramid with 3 rows"""
    for i in range(rows): 
        spaces = " " * (rows - i - 1) # print spaces
        stars = "*" * (2 * i + 1) # print stars
        print(spaces + stars)

print_pyramid(3) # calling function

              # METHOD 2

def print_pyramid(rows):
    for i in range(1, rows + 1):
        for j in range(1, i +1):
            print(j, end="")
        print()

print_pyramid(3)


                            # PRINT_NUMBER_PYRAMID
""" write a function using nested loops to print_number_pyramid(rows)
- prints number pyramid. Example(rows=3):
1
12
123 """

# SOLUTION

def print_number_pyramid(rows):
    for i in range(1, rows + 1):
        for j in range(1, i +1):
            print(j, end="")
        print()

print_number_pyramid(3)