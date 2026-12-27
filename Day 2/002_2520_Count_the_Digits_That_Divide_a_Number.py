# 2520. Count the Digits That Divide a Number
# LeetCode gives a positive integer with no zero digits.

# Solution 1

class Solution:
    def countDigits(self, num: int) -> int:
        count = 0
        n = num

        while n > 0:
            digit = n % 10

            if num % digit == 0:
                count += 1

            n //= 10

        return count


# Time Complexity:
# Best Case    : O(d)
# Average Case : O(d)
# Worst Case   : O(d)

# Auxiliary Space Complexity: O(1)

# Where d is the number of digits in num.
# Time Complexity can also be written as O(log num).

# Solution 2

class StringSolution:
    def countDigits(self, num: int) -> int:
        count = 0

        for i in str(num):
            digit = int(i)

            if num % digit == 0:
                count += 1

        return count


# Time Complexity:
# Best Case    : O(d)
# Average Case : O(d)
# Worst Case   : O(d)

# Auxiliary Space Complexity: O(d)