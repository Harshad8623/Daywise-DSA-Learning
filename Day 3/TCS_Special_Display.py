# TCS : Special display

num = int(input())
l = len(str(num))
n = num
add = 0
while n > 0:
    add = add + (n % 10) ** l
    n //= 10
print("YES" if num == add else "NO")

# Another solution — Pure mathematical approach ⭐
# Solution 2 - Pure Mathematical Approach

num = int(input())

n = num
digits = 0

while n > 0:
    digits += 1
    n //= 10

if num == 0:
    digits = 1

n = num
total = 0

while n > 0:
    total += (n % 10) ** digits
    n //= 10

print("YES" if num == total else "NO")

# Time Complexity: O(D)
# Auxiliary Space Complexity: O(1)