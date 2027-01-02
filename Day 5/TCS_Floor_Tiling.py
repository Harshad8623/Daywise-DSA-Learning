# Floor Tiling

a, b = map(int, input().split())

m, n = a, b

while n != 0:
    m, n = n, m % n

print(m, (a // m) * (b // m))

# Best Case TC: O(1)
# Worst Case TC: O(log(min(a, b)))
# Auxiliary Space Complexity: O(1)

import math
a, b = map(int, input().split())
gcd = math.gcd(a, b)

print(gcd, (a // gcd) * (b // gcd))

# Time Complexity: O(log(min(a, b)))
# Auxiliary Space Complexity: O(1)