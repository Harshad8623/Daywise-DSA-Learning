# TCS Lucky Lockers

# Solution 1
from math import isqrt
a, b = map(int, input().split())
count = 0
for i in range(a, b + 1):
    if i == 2:
        count += 1
    elif i <= 1:
        continue
    else:
        for j in range(2, isqrt(i) + 1):
            if i % j == 0:
                break
        else:
            count += 1
print(count)

# Improved Solution
from math import isqrt

a, b = map(int, input().split())

count = 0

for i in range(max(a, 2), b + 1):
    for j in range(2, isqrt(i) + 1):
        if i % j == 0:
            break
    else:
        count += 1

print(count)

# Time Complexity: O((b - a + 1) * √b)
# Auxiliary Space Complexity: O(1)
"""
Small improvement

You don't need to handle i == 2 separately.
if i == 2:
    count += 1
When i = 2, your inner loop becomes:
range(2, isqrt(2) + 1)
range(2, 2)
The loop executes zero times. Since no break occurs, the else block automatically executes and increases the count.

You can also skip numbers below 2 using max(a, 2).
"""

# Solution 2 : Lucky Lockers (Optimised Approach) using Sieve of Eratosthenes

from math import isqrt
a, b = map(int, input().split())
large = max(a, b)
ls = [True] * (large + 1)
ls[0] = ls[1] = False
for i in range(2, isqrt(large) + 1):
    if ls[i]:
        for j in range(i * i, large + 1, i):
            ls[j] = False
count = 0
for k in range(a, b + 1):
    if ls[k]:
        count += 1
print(count)


# TCS - Lucky Lockers
# Approach - Segmented Sieve of Eratosthenes

from math import isqrt

def count_primes(L, R):

    # Step 1: Find primes up to square root of R
    limit = isqrt(R)

    base = [True] * (limit + 1)
    base[0] = base[1] = False

    for i in range(2, isqrt(limit) + 1):
        if base[i]:
            for j in range(i * i, limit + 1, i):
                base[j] = False

    # Step 2: Create a list for the required range
    segment = [True] * (R - L + 1)

    # Step 3: Handle 1
    if L == 1:
        segment[0] = False

    # Step 4: Mark composite numbers
    for p in range(2, limit + 1):
        if base[p]:

            first = ((L + p - 1) // p) * p
            start = max(p * p, first)

            for j in range(start, R + 1, p):
                segment[j - L] = False

    # Step 5: Count prime numbers
    return sum(segment)


L, R = map(int, input().split())
print(count_primes(L, R))