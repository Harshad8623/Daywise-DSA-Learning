# LeetCode 728 - Self Dividing Numbers

# Solution 1 - Mathematical Approach
class Solution:
    def selfDividingNumbers(self, left: int, right: int) -> list[int]:
        ls = []

        for num in range(left, right + 1):
            n = num

            while n > 0:
                digit = n % 10

                if (digit == 0) or (num % digit != 0):
                    break

                n //= 10

            if n == 0:
                ls.append(num)

        return ls

# Time Complexity: O(N * D)
# Auxiliary Space Complexity: O(1)
# Output Space Complexity: O(K)

# N = Total numbers in the given range
# D = Number of digits in right
# K = Total self-dividing numbers found

