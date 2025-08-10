#NP03CS4A220163 Aniket Dhakal#

def calculate_sum(low, high):
    if not isinstance(low, int) or not isinstance(high, int):
        return None 
    if low > high:
        return None 
    if low == high:
        return low
    else:
        return low + calculate_sum(low + 1, high)

# Prompt the user for their low and high numbers in according to their ID
try:
    low = int(input("Enter the low number: "))
    high = int(input("Enter the high number: "))
except ValueError:
    print("Invalid input")
    exit()

# Calculate the sum of integers between the low and high numbers
sum = calculate_sum(low, high)
if sum is None:
    print("Invalid input range")
else:
    print("The sum of integers between the last digit of your ID", low, "and", high, "is", sum)