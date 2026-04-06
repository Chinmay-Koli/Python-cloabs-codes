import calendar

def display_calendar(year, month):
    # Create a TextCalendar object
    cal = calendar.TextCalendar(calendar.SUNDAY)
    # Format and print the calendar of the given month
    print(cal.formatmonth(year, month))

# Test the function
if __name__ == "__main__":
    year = int(input("Enter the year: "))
    month = int(input("Enter the month (1-12): "))
    
    if 1 <= month <= 12:
        print("\nCalendar:")
        display_calendar(year, month)
    else:
        print("Invalid month entered. Please enter a month between 1 and 12.")
