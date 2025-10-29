# ASSIGNMENT 1 (WHILE LOOP)
"""Using the concept of while loop, write the code for a password checker.
 The code will initialize a password and allow the user to input a password into the system, 
 while the users password does not match the already initialized one after three attempt,
 the user will receive a message to try again later but if the users password matches 
 the initialized password before the maximum attempt is exhausted, the user receives a login
 successful message.  

# SOLUTION

password = "data engineering"
attempts = 0

print("Welcome to Ndubuwa Allwell's Portal! ")

while attempts < 3:
    user_password = input("Please enter your password: ")
    if user_password == password:
        print("Login successful!")
        break
    attempts +=1
    print("Incorect password, try again!")

if attempts == 3:
    print("Password limit exceeded, try again after 5 seconds!") """

# ASSINMENT 2 (USING NESTED FOR LOOP)
#""" Using the concept of for loop, do a multiplication table 
#from one to twelve i.e over the range 1, 13 """

# SOLUTION

task = ("Multiplication Table")
for n in range(1, 13):
    print(f"\nTable for {n}:")
    for i in range(1, 13):  
      print(f"{n} x {i} = {n * i}")
      




