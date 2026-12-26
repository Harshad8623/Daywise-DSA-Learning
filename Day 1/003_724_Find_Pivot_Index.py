# 724. Find Pivot Index
# 24 December 2026 | Easy | Arrays and Prefix Sum
# https://leetcode.com/problems/find-pivot-index/
#
# Return the first index where the sum on the left equals the sum on the right.
# Exclude the number at that index from both sums. An empty side has sum 0.
# Return -1 if no such index exists.
#
# Example: nums = [1, 7, 3, 6, 5, 6]
# At index 3, the left sum is 1 + 7 + 3 = 11 and the right sum is 5 + 6 = 11.
# Answer: 3


# 1. Brute force - Calculate both sums again at every index
class BruteForceSolution:
    def pivotIndex(self, nums: list[int]) -> int:
        for i in range(len(nums)):

            left_sum = sum(nums[:i])       # All numbers before i
            right_sum = sum(nums[i + 1:])  # All numbers after i

            if left_sum == right_sum:
                return i

        return -1

# Time complexity: O(n^2) - Slicing and summing take O(n) at each index.
# Space complexity: O(n) - Slicing creates temporary lists.


# 2. Optimal solution - Update the left and right sums as we move
class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        left_sum = 0
        right_sum = sum(nums)

        for i in range(len(nums)):
            # Remove the current number from the right before comparing.
            right_sum -= nums[i]

            if left_sum == right_sum:
                return i

            # The current number belongs to the left side of the next index.
            left_sum += nums[i]

        return -1

# Time complexity: O(n) - One pass for sum(nums) and one pass for the loop.
# Space complexity: O(1) - We keep only a few variables.

# Improved Readability Using enumerate()
class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        right_sum = sum(nums)
        left_sum = 0

        for i, num in enumerate(nums):
            right_sum -= num

            if left_sum == right_sum:
                return i

            left_sum += num

        return -1

"""
Another Solution — Mathematical Approach
We know that:

Total = LeftSum + CurrentElement + RightSum

At the pivot index:

LeftSum = RightSum

Therefore:

boxed{Total = 2 \times LeftSum + CurrentElement}
"""

class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        total = sum(nums)
        left_sum = 0

        for i, num in enumerate(nums):
            if 2 * left_sum + num == total:
                return i

            left_sum += num

        return -1