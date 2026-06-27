import calendar

year = int(input("Enter year: "))
month_input = input("enter month (number or full name): ")

if month_input.isdigit():
    month = int(month_input)
else:
    month =  {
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
    
    month = month.get(month_input.lower())
    
if month is None or month < 1 or month > 12:
    print("invalid month entered")
else:
    print(calendar.month(year, month))