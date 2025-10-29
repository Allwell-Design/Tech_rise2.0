# QUESTION 1
"""   Coding Question 1: Temperature Converter Function (10 points)
*
Write two functions:

1. celsius_to_fahrenheit(celsius) - converts Celsius to Fahrenheit
2. fahrenheit_to_celsius(fahrenheit) - converts Fahrenheit to Celsius

Formula: F = (C × 9/5) + 32
Formula: C = (F - 32) × 5/9

Test your functions with:
• celsius_to_fahrenheit(0) should return 32.0
• fahrenheit_to_celsius(98.6) should return 37.0  """

# SOLUTION
def celsius_to_fahrenheit(celsius):
    """ Conversion of celsius to fahrenheit"""
    return(celsius*9/5) + 32

def fahrenheit_to_celsius(fahrenheit):
     """ Conversion of fahrenheit to celsius"""  
     return(fahrenheit-32)*5/9

# Conversion examples
print(f"0°C to Fahrenheit: {celsius_to_fahrenheit(0)}")
print(f"98.6°F to Celsius: {fahrenheit_to_celsius(98.6)}")
