# QUESTION 2
""" Write a code to print out a range of months in a year. The system should be
able to prompt for a particular year, start month and end month. After which, it
will print out a range of calender for that period specified. Both the start month
and end month should be able to take in either the number or the month name."""

# SOLUTION

import calendar

def get_month_number(month_name):
    """ Convert month name to number"""
    month_name = month_name.capitalize()
    for i, name in enumerate(calendar.month_name):
        if name == month_name:
            return i
    return None

def print_monthly_calendars(year, start_month, end_month):
    """ Print calendars for a range of months"""
    for month in range(start_month, end_month + 1):
        print(calendar.month(year, month))
        print() # Empty line for separation

def get_month_input(prompt):
    """ Get month input from user and convert to number"""
    while True:
        month_input = input(prompt)
        try:
            return int(month_input)
        except ValueError:
            month_number = get_month_number(month_input)
            if month_number is not None:
                return month_number
            print("Invalid month. Please enter a number between 1 and 12 or a valid month name.")

def main():
    year = int(input("Enter the year: "))
    start_month = get_month_input("Enter the start month (name or number): ")
    end_month = get_month_input("Enter the end month (name or number): ")

    if start_month > end_month:
        print("Invalid range. Start month must be before or equal to end month.")
        return
    
    print_monthly_calendars(year, start_month, end_month)

if __name__ == "__main__":
    main()
