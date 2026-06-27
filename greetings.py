import datetime

date = datetime.datetime.now()
hour = int(date.strftime("%H"))

message = "Good"
name = input("what is your name").strip().upper()

if hour < 12:
    message += " morning"
elif hour < 16:
    message += " Afternoon"
elif hour < 18:
    message += " Evening"
else:
    message += " Night"

print(f" hello {name}, {message + " how are you doing"}")