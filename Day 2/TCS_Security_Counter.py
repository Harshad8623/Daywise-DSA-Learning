# TCS Style - Security Counter
# Input: one integer from 0 to 10**18.
# Count positions from the right, starting at 1.
# Output: the absolute difference between the two position sums.
# Example: 38146 -> abs((6 + 1 + 3) - (4 + 8)) = 2

num = int(input())

odd_sum = 0
even_sum = 0

while num > 0:
    odd_sum += num % 10
    num //= 10

    # If no digits remain, 0 % 10 adds zero.
    even_sum += num % 10
    num //= 10

print(abs(odd_sum - even_sum))

# d is the number of digits. Each iteration handles up to two digits.
# Time Complexity:
# Best Case    : O(d)
# Average Case : O(d)
# Worst Case   : O(d)
# Auxiliary Space Complexity: O(1)