
# QUESTION 1
"""Write a code to do the following: the code takes in two numbers A and B.
It then substracts B from A if A is greater than B with the message"A-B='A-B'"
where 'A-B' is the difference of A., it then substracts A from B and gives the
message "B-A='B-A'" where 'B-A' the  difference between B and A. When both conditions
are negative, the program should give the corresponding message. """

# SOLUTION

A = float(input("Enter number A:"))
B = float(input("Enter number B:"))

if A > B:
    print(f"A-B = {A - B}")
elif A < B:
    print(f"B-A = {B - A}")
else:
    print("A and B are equal.")
    

# Question 2
"""write a code to take in string of any length.
if there are spaces between words, they are removed.
non alphabetical charaters are also removed. if the 
index of a particular alphabet is even, the program converts
it to a capital letter and if the index number is odd, 
it is converted to a small letter. the resulting string is then 
printed out.Note: Do not use any list when writing the code. """

# SOLUTION

input_str = input("Enter a string: ").replace(" ", "")
result = ""
index = 0

for char in input_str:
    if char.isalpha():
        result += char.upper() if index % 2 == 0 else char.lower()
        index += 1
print(result)

# QUESTION 3
"""Okoro and sons cmpany recently advertised vacancies. The number of 
applicants are much and have to be pruned down while the successful
applicants are to be fixed in the following departments:
Engineering, Admin, Customer Care and Security based on certain criteria.
The company has a policy of not employing people that are not up to 18
years. Any man not up to 25 years old is placed in Customer care department.
Any woman below 31 years is also placed in Customer care department.
Any man below 45 years old is posted to the Engineering depart. The rest 
of the women are posted to the Admin department. The rest of men are recruited
as security men. All successful applicants should not exceed 50 years of age
Write a code to place all the personnel in their various departments accordingly
immediately they make their application( if they are eligible)  """

# SOLUTION

def applicant_placement(name, age, gender):
    if not 18 <= age <= 50:
        return f"{name} is not eligible for employment."
    if gender.lower() == "male":
        if age < 25: return f"{name} is placed in Customer Care department."
        if age >= 31: return f"{name} is placed in Customer Care depaertment."
        elif age < 45: return f"{name} is placed in Engineering department."
        else: return f"{name} is placed in Security department."
    else:
        if age < 31: return f"{name} is placed in Customer Care department."
        else: return f"{name} is placed in Admin department."

while True:
    name = input("Enter name (or 'quit' to exit): ")
    if name.lower() == "quit": break
    age = int(input("Enter age:"))
    gender = input("Enter gender (male/female): ")
    print(applicant_placement(name, age, gender))


