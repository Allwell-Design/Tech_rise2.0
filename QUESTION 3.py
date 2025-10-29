
# QUESTION 3

"""  Write a function validate_password(password) that checks:
• At least 8 characters long
• Contains at least one uppercase letter
• Contains at least one lowercase letter
• Contains at least one digit

Return True if all conditions met, False otherwise.

Test cases:
• validate_password('Hello123') should return True
• validate_password('hello') should return False   """

# SOLUTION

def validate_password(password):
    """ Validate a password based on the underlisted conditions
    * At least 8 characters long
    * Contains at least one uppercase letter
    * Contains at least one lowercase letter
    * Contains at least one digit  """

    if (len(password) >= 8
        and any(char.isupper() for char in password)
        and any(char.islower() for char in password) 
        and any(char.isdigit() for char in password)):
        return True
    return False

# Calling function:
print(validate_password("Hello123"))
print(validate_password("hello"))