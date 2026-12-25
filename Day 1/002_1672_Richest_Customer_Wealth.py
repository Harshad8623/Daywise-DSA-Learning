# 1672. Richest Customer Wealth
# 24 December 2026 | Easy | 2D arrays, map(), sum() and max()
# https://leetcode.com/problems/richest-customer-wealth/
#
# m = number of customers (rows)
# n = number of banks per customer (columns)
# Add each customer's balances, then return the largest total.
#
# Example             Total      Highest so far
# [1, 5]              6          6
# [7, 3]              10         10
# [3, 5]              8          10
#
# Each class has a different name so all versions work in one file.
# For LeetCode, copy one class and name it Solution.


# 1. My first solution - Store all customer totals
class ListSolution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        return max(list(map(sum, accounts)))

# Time complexity: O(m * n) - Sum m rows of n balances and find the maximum.
# Extra space: O(m) - The list stores one total per customer.


# 2. My second solution - Track the highest total
class OriginalLoopSolution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        highest = float("-inf")
        for i in accounts:
            if sum(i) > highest:
                highest = sum(i)
        return highest

# Time complexity: O(m * n) - A row is summed twice if it sets a new high.
# Extra space: O(1) - Only a few variables are needed.


# 3. Improved loop - Calculate each total once
class LoopSolution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        highest = 0  # All balances in this problem are positive.

        for customer in accounts:
            wealth = sum(customer)
            if wealth > highest:
                highest = wealth

        return highest

# Time complexity: O(m * n) - Each balance is read once.
# Extra space: O(1) - Keep only the current total and the highest total.


# 4. Improved one-liner - Give the totals directly to max()
class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        return max(map(sum, accounts))

# Time complexity: O(m * n) - Each customer's balances are summed once.
# Extra space: O(1) - max() reads one total at a time from map().



#  Brute Force Approach — Using Nested Loops

class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        highest = 0

        for i in accounts:
            wealth = 0

            for j in i:
                wealth += j

            if wealth > highest:
                highest = wealth

        return highest

# Time Complexity: O(m * n)
# Space Complexity: O(1)