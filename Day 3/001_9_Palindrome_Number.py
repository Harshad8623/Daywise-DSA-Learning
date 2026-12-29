# LeetCode 9 – Palindrome Number
# A palindrome reads the same forwards and backwards, like 121 or 1221.
# d = number of digits in x, ignoring the minus sign.
# Costs below are worst-case costs for LeetCode's fixed-size integers.
# Run this file to test all five approaches. For LeetCode, copy Solution 5.


# Solution 1 – Reverse the complete number
# Time: O(d) | Auxiliary space: O(1)
class FullReverseSolution:
    def isPalindrome(self, x: int) -> bool:
        if x < 0:
            return False

        num = x
        rev = 0

        while num > 0:
            rev = rev * 10 + num % 10
            num //= 10

        return x == rev


# Solution 2 – String slicing
# Time: O(d) | Auxiliary space: O(d) for the string and its reverse
class StringSlicingSolution:
    def isPalindrome(self, x: int) -> bool:
        s = str(x)
        return s == s[::-1]


# Solution 3 – Two pointers
# Time: O(d) | Auxiliary space: O(d) because str(x) creates a string
class TwoPointerSolution:
    def isPalindrome(self, x: int) -> bool:
        s = str(x)
        left = 0
        right = len(s) - 1

        while left < right:
            if s[left] != s[right]:
                return False

            left += 1
            right -= 1

        return True

# Solution 4 – Two pointers with an early check for negative numbers
# Time: O(d) | Auxiliary space: O(d)
# For negative numbers, this returns before creating the string.
class TwoPointerEarlyCheckSolution:
    def isPalindrome(self, x: int) -> bool:
        if x < 0:
            return False

        s = str(x)
        left = 0
        right = len(s) - 1

        while left < right:
            if s[left] != s[right]:
                return False

            left += 1
            right -= 1

        return True


# Solution 5 – Reverse half of the number
# Time: O(d) | Auxiliary space: O(1)
class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x < 0:
            return False

        # This also handles 0 before we check the last digit.
        if x < 10:
            return True

        # A positive number ending in 0 would need to start with 0.
        if x % 10 == 0:
            return False

        rev = 0
        while x > rev:
            rev = rev * 10 + x % 10
            x //= 10

        # Even digits: 1221 gives x = 12 and rev = 12.
        # Odd digits: 12321 gives x = 12 and rev = 123.
        # Use rev // 10 to ignore the middle digit in the odd case.
        return x == rev or x == rev // 10