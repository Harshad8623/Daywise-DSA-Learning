"""TCS-style problem: Mirror Tickets

Count the palindromes from L to R, including both ends.
A palindrome reads the same forwards and backwards. Zero also counts.

Constraints: 0 <= L <= R <= 100000
Sample input: 10 35
Sample output: 3
The three palindromes are 11, 22 and 33.

N = R - L + 1 (number of tickets)
D = number of digits in R (maximum digits per ticket)
"""


# Solution 1 - Reverse the complete number
# Time Complexity: O(N * D)
# Auxiliary Space Complexity: O(1)
def count_full_reverse(L: int, R: int) -> int:
    count = 0

    for num in range(L, R + 1):
        rev = 0
        n = num  # Keep the original number for comparison.

        while n > 0:
            rev = rev * 10 + n % 10
            n //= 10

        if rev == num:
            count += 1

    return count


# Solution 2 - Reverse half of the number
# Time Complexity: O(N * D)
# Auxiliary Space Complexity: O(1)
def count_half_reverse(L: int, R: int) -> int:
    count = 0

    for num in range(L, R + 1):
        # Every single digit, including zero, is a palindrome.
        if num < 10:
            count += 1
            continue

        # A positive number ending in zero cannot be a palindrome.
        if num % 10 == 0:
            continue

        rev = 0
        while num > rev:
            rev = rev * 10 + num % 10
            num //= 10

        # Even digits: 1221 gives num = 12, rev = 12.
        # Odd digits: 12321 gives num = 12, rev = 123. Drop the middle digit.
        if num == rev or num == rev // 10:
            count += 1

    return count


# Solution 3 - Reverse a string using slicing
# Time Complexity: O(N * D)
# Auxiliary Space Complexity: O(D)
def count_string(L: int, R: int) -> int:
    count = 0

    for num in range(L, R + 1):
        s = str(num)

        if s == s[::-1]:
            count += 1

    return count