a = int(input('number 1 : '))
b = int(input('number 2 : '))

if a > b:
    print(f"a - b = {a - b} ")
elif b > a:
    print(f"b - a = {b - a}")
else:
    if a == b:
        print('a and b are the same')
        
# the first 2 line of the code prompt you to enter 2 digits,
# then the if statement with 3 steps calculate the subtraction
# 1 first condition checks if a > b then  subtract b from a then print result
# 2 second condition checks if b > a then subtract a from b then print result
# 3 the condition occurs if both digits are equall