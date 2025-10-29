# QUESTION
""" Write a code that will print out all the days of a particular month
or calendar. The system should be able to prompt you for the year, month.
The value of the month should either be a number or a month name."""

# SOLUTION

import calendar

def get_month_number(month_name):
    """ Convert month name to number"""
    return list(calendar.month_name).index(month_name.capitalize()) 

def print_monthly_calendar(year, month):
    """ Print monthly calendar for given year and month"""
    try:
        print(calendar.month(year, month))
    except IndexError:
        print("Invalid month. Please enter a number betweeen 1 and 12 or a valid month name.")

def main():
    try:
        year = int(input("Enter the year: "))
    except ValueError:
        print("Invalid year. Please enter a valid year.")
        return
    
    month_input = input("Enter the month (number or name): ")

    try:
        month = int(month_input)
        if month < 1 or month > 12:
            print("Invalid month. Please enter a number between 1 and 12 or or a valid month name.")
            return
    except ValueError:
        try:
            month = get_month_number(month_input)
        except ValueError:
            print("Invalid month. Please enter a number between 1 and 12 or a valid name.")
            return
        
    print_monthly_calendar(year, month)
    
if __name__ == "__main__":
      main()