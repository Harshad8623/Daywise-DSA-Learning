# TCS-style practice B | Bus Seats | 24 December 2026
#
# Read the bus capacity on the first line and group sizes on the second.
# Consider groups in order. Seat the whole group if it fits.
# Otherwise, skip that group and check the next one.
# Print the number of passengers seated, followed by the number of groups skipped.
#
# Sample input
# 10
# 4 8 3 3
#
# Sample output
# 10 1
#
# Seat 4 people, leaving 6 seats. Skip the group of 8.
# The two groups of 3 fill the remaining 6 seats.

capacity = int(input())
groups = list(map(int, input().split()))

allowed = 0
total_groups_skipped = 0

for group_size in groups:
    if group_size <= capacity:
        allowed += group_size
        capacity -= group_size
    else:
        # Count one skipped group, regardless of how many people are in it.
        total_groups_skipped += 1

print(allowed, total_groups_skipped)

# n = number of groups
# Time complexity: O(n) - Each group is checked once.
# Space complexity: O(n) - The list stores n group sizes.
# Extra space after reading the input: O(1).
