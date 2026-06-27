# Loop through numbers from 2 to 12
for i in range(2, 13):
    print(f"--- Multiplication Table for {i} ---")
    
    # Loop to multiply the number from 1 to 10
    for j in range(1, 11):
        print(f"{i} x {j} = {i * j}")
        
    # Print a blank line between tables
    print()
