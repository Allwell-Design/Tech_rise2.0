# a=5;
# b=6;
# sum=a+b;
# print(sum)

# def greet():
#     print("Hello from a function")

# def print_pyramid(rows):
#      """print centered pyramid with 3 rows"""
#      for i in range(rows): 
#         spaces = " " * (rows - i - 1) # print spaces
#         stars = "*" * (2 * i + 1) # print stars
#         print(spaces + stars)

# print_pyramid(3) # calling function  """

# def print_number_pyramid(rows):
#     for i in range(1, rows + 1):
#         for j in range(1, i +1):
#             print(j, end="")
#         print()

# print_number_pyramid(3)

# def print_pyramid(rows):
#     for i in range(1, rows + 1):
#         for j in range(1, i +1):
#             print(j, end="")
#         print()

# print_pyramid(3)

def get_age(name):
    user_age = input("How old are you? ")
    return f"{name}, you are {user_age} old. "


#print(get_age("Chima"))