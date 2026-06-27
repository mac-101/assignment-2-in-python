import calendar

# Function to convert month input to month number
def get_month(month_input):
    if month_input.isdigit():
        return int(month_input)

    months = {
        "january": 1,
        "february": 2,
        "march": 3,
        "april": 4,
        "may": 5,
        "june": 6,
        "july": 7,
        "august": 8,
        "september": 9,
        "october": 10,
        "november": 11,
        "december": 12
    }

    return months.get(month_input.lower())

# Input year
year = int(input("Enter year: "))

# Input start and end months
start_input = input("Enter start month (number or full name): ")
end_input = input("Enter end month (number or full name): ")

start_month = get_month(start_input)
end_month = get_month(end_input)

# Validate inputs
if (start_month is None or end_month is None or
        start_month < 1 or start_month > 12 or
        end_month < 1 or end_month > 12):
    print("Invalid month entered.")
elif start_month > end_month:
    print("Start month must be before or equal to end month.")
else:
    print(f"\nCalendar from {calendar.month_name[start_month]} "
          f"to {calendar.month_name[end_month]}, {year}\n")

    for month in range(start_month, end_month + 1):
        print(calendar.month(year, month))