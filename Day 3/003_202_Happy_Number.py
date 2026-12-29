# Leetcode 202 – Happy Number

# Solution 1 - Hash Set Approach

# Time Complexity: O(log n)
# Auxiliary Space Complexity: O(log n)  # Upper bound
class Solution:
    def isHappy(self, n: int) -> bool:
        s = set()
        while n > 1:
            num = n
            total = 0
            while num > 0:
                digit = num % 10
                total = total + digit ** 2
                num //= 10
            if total in s:
                break
            s.add(total)
            n = total
        return n == 1

# Understand the second logic using Floyd's Cycle Detection
# https://chatgpt.com/s/t_6b3411f7e8188191887190b4ebde10ac