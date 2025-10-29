# Retirement Age Calculator

# worker_age = input("Enter workers age: ").strip()
# if worker_age.isdigit():
#     age = int(worker_age)
#     retirement_age = age + 35
#     print(retirement_age) 
# else:
#    print("Your age is not permitted in this format") # Error handling with if/else statement

# try:
#     value = int(input("Enter a number:"))  # used to catch a value error.
#     result = 100/value
#     print(result)

# except: # except ValueError:
#     print("You cannot divide by zero.")  # print("You cannot divide by zero.")


# try:
#     value = int(input("Enter a number:"))
#     result = 100/value
#     print(result)

# except ZeroDivisionError: # except ValueError:
#     print("You cannot divide by zero.")  # print("You cannot divide by zero.")
# except ValueError:
#     print("Enter number in figures")
# finally:
#     print("Smile! 😊😊😊😊")

# Retirement Age Calculator

# try:
#      worker_age = input("Enter workers age: ").strip()
#      if not worker_age.isdigit():
#        raise ValueError ("Enter age in figure")
#      age = int(worker_age)
#      if not 18 <= age <= 25:
#        raise ValueError ("Workers age must be between 18 and 25") 
# except ValueError as e:
#      print(f"Enter correct information: {e}")
# else:
#     retirement_age = age + 35
#     print(f"You will retire at age {retirement_age} years old.") # Error handling with if/else statement
# finally:
#     print("Work home happy! 😁👌")

#     # OPEN USER 4
# try:
#   user_data = open("data.txt", "r")
#   content = user_data.read()
# except User_dataNotFoundError:
# print("User_data not found.")
# Finally:
# print("Closing file...")

# EVEN NUMBERS COLLECTION

#even_numbers = []  # initialize a collection list to be empty

# while True: # To allow the list to keep growing
#   try: # used to handle error
#       numbers = input("Enter an even numbers: ").strip()
#       if not numbers.isdigit():  # check if number entered is digit
#           raise ValueError ("Not digit")
#       x = int(numbers)
#       if x < 2:
#           raise ValueError ("Number less than 2")
#   except ValueError as v: # Runs when there's error
#      print(f"the number is{even_numbers}")   # Error handling with if/else statement
#   else: # Runs when there's no error
#       if x % 2 == 0:
#          even_numbers.append(x)
#          print(even_numbers)
#       else:
#          print("not even")
#   finally:
#      print("Sorry we met a dead end")

#CLASS OF ERROR(EXCEPTION)

class ZeroError(Exception):
  """ This is the error raised if the number is zero"""
  pass
even_numbers = []  # initialize a collection list to be empty

while True: # To allow the list to keep growing
   try: # used to handle error
       numbers = input("Enter an even numbers: ").strip()
       if not numbers.isdigit():  # check if number entered is digit
           raise ValueError ("Not digit")
       x = int(numbers)
       if x == 0:
          raise ZeroError  ( "Enter a number greater than 0")
       if x < 2:
           raise ValueError ("Number less than 2")
   except ZeroError as p:
   except ValueError as v: # Runs when there's error
        print(f"the number is{even_numbers}")   # Error handling with if/else statement
   else: # Runs when there's no error
       if x % 2 == 0:
          even_numbers.append(x)
          print(even_numbers)
       else:
          print("not even")
   finally:
      print("Sorry we met a dead end")