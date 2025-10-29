def greet():
    print("Hello")

greet()   

a = 5
b = 6
def multiply(n, m = 10): # takes two numbers n and m
    """  This is for multiplication"""

print(n*m)

multiply(2, 3)
multiply(5, 6) 

def names(name):
    print("Hello, + name")

names("Mike") 

def fruits(fruit1, fruit2):
     print(f"I like{fruit1}. But i love {fruit2}")

fruits("Banana", "Udara")
x = fruits("Banana", "Udala")
print(f" The fruit i love is in {x}")


def add(n,m):
    return n+m

y = add(2, 3)
print(y)
    
def fruits(fruit1, fruit2):
    return f"I like{fruit1}. But i love {fruit2}"

print(fruits("apple", "orange"))


def discount(price, percentage):
    d = price * percentage/100
    selling_price = price - d
    return selling_price

discount(400,20) 
sp  = discount(400, 20)
print(sp)

 def i(*args)

def add(*numbers):
    total = sum(numbers)
    return total
y = add(10, 20, 30)
print(y)

def user_profile(**details):
    profile = {}
    for key, value in details.items():
        profile[key] = value
    return profile
    
user = user_profile(name = "John", age = 35, gender = "male")
print(user)  

price = "%"
def discount(price, percentage):
     d = price * percentage/100
     selling_price = price - d
     return selling_price

discount(400,20) 
sp  = discount(400, 20)
print(sp)
print(price)

unsorted = [5, 2, 8, 1, 9]
print(sorted(unsorted))

def multiply(a, b = 2):
    return(a*b)
print(multiply(5))

def myFunction():
    print('Hello')

myFunction()