# length=28
# width=14
# area= length * width
# print(area)

# str = "Hello World!"
# print(str)
#  print(str[-6])
# print(str[2:5])
# print(str[:-4])
# print(str[2:])
# print(str * 2)
# print(str + "TEST")

# list = ["abcd", 789, 2.23, "john", 70.2]
# tinylist = [123, "john"]
# print(list)
# print(list[-5])
# print(list[1:3])
# print(list[2:])
# print(tinylist)
# print(tinylist * 2)
# print(list + tinylist)

# dict = {}
# dict["one"] = "This is one"
# dict[2] = "This is two"
# tinydict = ("name", "john", "code", 6734, "dept", "sales" )
# print(dict["one"])
# print(dict[2])
# print(tinydict)
# print(dict)
# set1 = {123, 456, 5, 6}
# set2 = {"Java", "Python", "Javascript"}
# print(set1)
# print(set2)
# print(set1, set2)

# a = True
# print(a)
# print(type(a))

# a = 10
# b = 2.12
# c = "Hello"
# d = (10, 20, 30)
# e = [10, 20, 30]
# print(type(a))
# print(type(b))
# print(type(c))
# print(type(d))
# print(type(e))

# x = 10
# print("x=", x)
# print("type of x =", type(x))

# a = int(1)
# b = int(2.2)
# c = int("3.3")
# print("Conversion to integer data type")

# float(5)
# print(float)

# print(ord('a'))
# print(ord('A'))

# var1 = 5
# print(var1)
# var2 = "Obi"
# print(var1)

# var1 = 5
# var2 = "Obi"
# result = str(5) + "Obi"
# print(result)


# list = ["Obi", "Ada", 26, 31]
# dict = {"name": "Obi", "age": 25}
# print(type(list))
# print(type(dict))

# list = ["Obi", "Ada", 26, 37, 55, "Grace", 20, 36]
# print(list[2:5])
# print(list[2::2])
# print(list[2:5:2])
# print(list[2:6:3])
# print(list[2:])

# str1 = "Hello World"
# print(str1*2)

# str1 = "Hello "
# str2 = "World"
# print(str1+str2)

# str1 = "Ada goes to school"
# print(str1[3:])
# print(str1[:6])
# print(str1[4])

# str1 = "i am a boy"
# print(str1[3:])

# create = "List"
# list = []
# print(list)

# create = "Turple"
# turple = (5,)
# print(turple)
# print(type(turple))

# MAKING CHANGES IN TUPLE

# tup1 = ("Obi", "Ada", 25, 58, "Uche", 101)
# tup1 = list(tup1)
# print(tup1)

# tup1[2] = 35
# tup1 = tuple(tup1)
# print(tup1)

# TO APPEND: Means to add to the very last
# list = ["Obi", "Ada", 26, 37, 55, "Grace", 20, 36]
# list.append(5)
# print(list)

# TO POP: MEANS TO REMOVE THE LAST NUMBER IN THE LIST
# list = ["Obi", "Ada", 26, 37, 55, "Grace", 20, 36]
# list.pop(5) '''ANSWER: ['Obi', 'Ada', 26, 37, 55, 20, 36] A number with an index of 5 was removed.'''
# print(list)

# list = ["Obi", "Ada", 26, 37, 55, "Grace", 20, 36]

# list.pop() ANSWER: ['Obi', 'Ada', 26, 37, 55, 'Grace', 20] '''Last number removed.'''
# print(list)

# DICTIONARY
# dict1 = {"name": "Obi", "age": 25, "gender": "Male"}
# dict1["name"]
# print(dict1["name"]) ANSWER: Obi

# SET: set will not repeat any number for you
# set1 = {2, 3, 3, 5, 7, 5, 9}
# print(set1) ANSWER: {2, 3, 5, 7, 9}
# set2 = {"age", "Man", "Age", "man"}
# print(set2)

# CAPITAL "A" IS NOT EQUAL TO SMALL LETTER "a"
# print(ord("a")) ANSWER: 97
# print(ord("A"))  ANSWER: 65

# """PYTHON OPERATORS
# used to perform operations 
# list = [90, 91, 140, 120, 70, 18]
# Adult = []
# for item in list:
#  if item<=100:
#    Adult.append(item)
#    print(Adult)

# """MEMBERSHIP (IN & ELSE)"""
# fruits = ["orange", "banana", "cashew"]
# if "apple" in fruits:
#      print("True")
# else:
#      print("item is not an apple")
# METHODS-------STRING METHODS
# name = "alice"
# print(name.upper())
# name = "alice"
# print(name.encode()) ANSWER: b'alice'
# name = "alice uche"
# """print(name.split(" "))
# first_name = (name.split(" "))[0]
# print(first_name)
# new_name = name.replace("alice", "emeka")
# print(new_name)
# first_name = name.replace("alice", "emeka").split(" ")[0]
# print(first_name)
# x = [1, 2, 3, 4, 5, 6, 7]
# print(len(x))
# y = "Hello" "World"
# print(len(y))
# print(max(x))
# print(min(x))
# print(max(y))
# print(min(y))

# if 3<2:
#     print(5)
# else:
#     print(10)
# age = "75"
# age = int(age)
# print(type(age))

# lst = ["apple", "banana", "orange"]
# lst.append("beans")
# print(list)
# lst.insert(1, "orange")
# print(lst)
# lst.pop()
# print(lst)

# lst = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# for num in lst:
# #  print(num)
#  print(num * 2)

# rg = range(50)
# HR = [150, 160, 110, 90, 100, 120, 91, 94, 96, 153, 200, 270]
# if x<2
# for even_number in HR:
#     print(even_number)

# rg = range(50)
# even = []
# for i in rg:
#     if i % 2 == 0 and i>0:
#         even.append(i)
# even.append(50)
# print(even)

lst = [150, 160, 110, 90, 100, 120, 91, 94,96, 153, 200, 270, 20, 16, 112, 115, 125]
new_born = []
children = []
adult = []
outlier = []
for rate in lst:
    if 125<=rate <=153:
        new_born.append(rate)
    elif 110<=rate<=120:
        children.append(rate)
    elif 90<=rate<=100:
        adult.append(rate)
    else:
        outlier.append(rate) 
        print("new_born heart rates:", new_born)
        print("children heart rates:", children)
        print("adults heart rates:", adult)
        print("outliers heart rates:", outlier)

  