# 1281. Subtract the Product and Sum of Digits of an Integer
# Given a positive integer n, return the product of its digits minus their sum.
# Example: 234 -> (2 * 3 * 4) - (2 + 3 + 4) = 24 - 9 = 15
#
# Let d be the number of digits in n. We count each arithmetic operation
# as constant time for the integers in this problem.

from math import prod


# Solution 1: Extract digits using % and // (recommended for LeetCode).
# Best, average and worst time: Θ(d). The loop runs once per digit.
# Auxiliary space: Θ(1). We use a fixed number of variables.
class Solution:
    def subtractProductAndSum(self, n: int) -> int:
        add = 0
        mul = 1

        while n > 0:
            digit = n % 10  # Get the last digit.
            add += digit
            mul *= digit
            n //= 10        # Remove the last digit.

        return mul - add


# Solution 2: Convert the number to a list of digits.
# Best, average and worst time: Θ(d). Each pass visits all d digits.
# Auxiliary space: Θ(d). The string and the list grow with d.
class StringSolution:
    def subtractProductAndSum(self, n: int) -> int:
        digits = list(map(int, str(n)))
        return prod(digits) - sum(digits)