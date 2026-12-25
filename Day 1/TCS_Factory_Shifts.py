# TCS-style practice A | Factory Shifts | 24 December 2026
#
# Read one line of hourly production counts.
# Print the total units produced, followed by the highest hourly count.
#
# Sample input
# 12 4 0 9
#
# Sample output
# 25 12
#
# The total is 12 + 4 + 0 + 9 = 25. The largest count is 12.

# Save the counts in a list so both sum() and max() can read them.
hours = list(map(int, input().split()))
print(sum(hours), max(hours))

# n = number of hourly counts
# Time complexity: O(n) - Reading, summing and finding the maximum each take one pass.
# Space complexity: O(n) - The list stores n counts.
# Extra space after reading the input: O(1).
