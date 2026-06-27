numbers = []
for x in range(5):
    y = int(input("write a number : ")) 
    numbers.append(y)
    
def calc_mean():
    total = sum(numbers)
    divisor = len(numbers)
    mean = total / divisor
    print(str(int(mean)))
    
calc_mean()