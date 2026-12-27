# LeetCode 7. Reverse Integer
# Reverse the digits and keep the sign. Return 0 if the result overflows.
# Both versions assume a signed 32-bit input.
# d is the number of digits in x, ignoring the sign.


# My original solution
# Python can store 2 ** 31, which exceeds the signed 32-bit maximum.
class OriginalSolution:
    def reverse(self, x: int) -> int:
        if x > 0:
            sign = 1
            limit = (2 ** 31) - 1
        else:
            sign = -1
            limit = 2 ** 31

        x = abs(x)
        rev = 0

        while x > 0:
            if rev > limit // 10:
                return 0

            rev = rev * 10 + x % 10
            x //= 10

        return rev * sign


# Time Complexity:
# Best Case    : O(d) for nonzero inputs. Zero skips the loop.
# Average Case : O(d)
# Worst Case   : O(d)
# Auxiliary Space Complexity: O(1)


# Improved version of my solution
class Solution:
    def reverse(self, x: int) -> int:
        # Reversing INT_MIN overflows. Check it before taking abs(x).
        if x == -2147483648:
            return 0

        sign = -1 if x < 0 else 1
        limit = 214748364  # 2147483647 // 10
        x = abs(x)
        rev = 0

        while x > 0:
            # If rev equals the limit, the next digit must be 1 or 2.
            # It is the first digit of a valid 10-digit input.
            if rev > limit:
                return 0

            rev = rev * 10 + x % 10
            x //= 10

        return rev * sign


# Time Complexity:
# Best Case    : O(1) for INT_MIN or zero. Other inputs take O(d).
# Average Case : O(d)
# Worst Case   : O(d)
# Auxiliary Space Complexity: O(1)
