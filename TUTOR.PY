"""
sentence = "Learning Python is fun and Python is powerful"
print(sentence.count("powerful")) 

text = "Python Programming"
print(text.swapcase()) 

messy_text = "    Hello World   "
print(messy_text.rstrip()) 

sentence = "I like Java"
new_sentence = sentence.replace("Java", "Python")
print(new_sentence) 

text = "one one one"
print(text.replace("one", "two"))
print(text.replace("one", "two", 2)) 

sentence = "Python is awesome"
words = sentence.split()
print(words)
print(type(words))  

csv_data = "John, 25, Engineer"
data = csv_data.split(",")
print(data)  

words = ["python", "is", "fun"]
sentence = " ".join (words)
print(sentence) 

csv_line = ",".join(["Alice", "30", "Doctor"])
print(csv_line)  

print("Python3".isalnum())  

text = "Hello"
text = "h" + text[1:]
print(text)   

text = "Hello"
text = text.replace("H", "F")
print(text)  

text = "Python is a high-level Programming language"
print(f"length:{len(text)}")
print(f"words:{len(text.split())}")
print(f"uppercase letters: {sum(1 for c in text if c.isupper())}")
print(f"lowercase letters: {sum(1 for c in text if c.islower())}")
print(f"spaces:{text.count("")}")  

def format_name(full_name):
    #Convert to title case and remove extra spaces
    full_name = full_name.strip().title()

    #Split into parts
    parts = full_name.split()

    if len(parts)>=2:
        first_name = parts(0)
        last_name = parts[-1]
        return f"{last_name}, {first_name}"
    else:
        return full_name
    print(format_name("john doe"))
"""

def greet():
    print("Hello from a function")
