# 1480. Running Sum of 1D Array
# Practice log | 24 December 2026 | Easy | Prefix Sum
# https://leetcode.com/problems/running-sum-of-1d-array/
#
# Example: [1, 2, 3, 4] -> [1, 3, 6, 10]
# n = len(nums). Space counts any new list created for the answer.
# All four methods use O(1) extra space if we exclude the output.
#
# Each class has its own name so you can try all four in this file.
# On LeetCode, submit one class and name it Solution.

from itertools import accumulate


# 1. Brute force
class BruteForceSolution:
    def runningSum(self, nums: list[int]) -> list[int]:
        s = []

        for i in range(len(nums)):
            # Start from zero and add all numbers from index 0 to i again.
            add = 0
            for j in range(i + 1):
                add += nums[j]
            s.append(add)

        return s

# Time complexity: O(n^2) - We do 1 + 2 + ... + n additions.
# Space complexity: O(n) - The new list s stores n sums.


# 2. My solution - Using an extra array
class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        s = []
        add = 0

        for i in nums:
            # Keep the previous sum and add only the current number.
            add = add + i
            s.append(add)

        return s

# Time complexity: O(n) - We visit each number once.
# Space complexity: O(n) - The new list s stores n sums.


# 3. In-place prefix sum - Changes the original list
class InPlaceSolution:
    def runningSum(self, nums: list[int]) -> list[int]:
        # The first number is already its own running sum.
        for i in range(1, len(nums)):
            nums[i] += nums[i - 1]

        return nums

# Time complexity: O(n) - We update each number after the first one once.
# Space complexity: O(1) - We reuse nums without creating a new list.


# 4. Python built-in approach - itertools.accumulate()
# Include "from itertools import accumulate" when submitting this solution.
class AccumulateSolution:
    def runningSum(self, nums: list[int]) -> list[int]:
        return list(accumulate(nums))

# Time complexity: O(n) - accumulate produces one running sum per number.
# Space complexity: O(n) - list() stores all n sums in a new list.
