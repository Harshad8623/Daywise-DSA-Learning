# TCS Style - Parcel Code
# Read one non-negative integer. Treat 0 as a single digit.
# Print the first digit, last digit and digit sum, separated by spaces.
# Example: 4020 -> 4 0 6
# Example: 0 -> 0 0 0

num = int(input())

first_digit = 0
last_digit = num % 10
total = 0

# Read digits from right to left. The last one we read is the first digit.
while num > 0:
    digit = num % 10
    first_digit = digit
    total += digit
    num //= 10

print(first_digit, last_digit, total)

# d is the number of digits in the input.
# Time Complexity (best, average and worst for d digits): O(d)
# Auxiliary Space Complexity: O(1)