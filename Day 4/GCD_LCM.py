num1 = int(input("Enter First Number : "))
num2 = int(input("Enter Second Number : "))
for i in range(1, min(num1, num2) + 1):
    if (num1 % i == 0) and (num2 % i == 0):
        gcd = i
print(gcd)

# Small Optimisation – Reverse Loop
num1 = int(input())
num2 = int(input())

for i in range(min(num1, num2), 0, -1):
    if num1 % i == 0 and num2 % i == 0:
        print(i)
        break

# Best Case: O(1)
# Worst Case: O(min(num1, num2))
# Space Complexity: O(1)


# Euclidian Algorithm : It is an efficient method to find the GCD of two numbers using the remainder (%) operator.
ls = list(map(int, input().split()))
a = max(ls)
b = min(ls)
"""
Is max() and min() necessary?
No. The Euclidean algorithm works even when the first number is smaller than the second number.

Suppose a = 18 and b = 48.
Step	a	b	a % b
1	    18	48	18
2	    48	18	12
3	    18	12	6
4	    12	6	0
5	    6	0	Stop
Notice that the first iteration automatically swaps the numbers.
"""
while b != 0:
    a, b = b, a % b
print(f"{a} is GCD of two numbers {ls}")

# Updated Solution
a, b = map(int, input().split())

while b != 0:
    a, b = b, a % b

print(a)

# Best Case TC: O(1)
# Worst Case TC: O(log(min(a, b))) for positive inputs
# Auxiliary Space: O(1)

# GCD using Recursion
def gcd(a, b):
    # Base case
    if b == 0:
        return a
    
    # Recursive call
    return gcd(b, a % b)

a, b = map(int, input().split())
print(gcd(a, b))


# Using Built in Functions
import math

print(math.gcd(12, 18))          # 6
print(math.gcd(12, 18, 30))      # 6
print(math.gcd(12, 18, 24, 36))  # 6
print(math.lcm(12, 8))
print(math.lcm(12, 8, 24))
print(math.lcm(9, 16))


import math

ls = [12, 18, 24, 36]

print(math.gcd(*ls))  # 6
# note that here math.gcd(ls) will not work


# GCD of Finding Multiple Elements
ls = list(map(int, input().split()))

a = ls[0]
for i in ls[1:]:
    b = i
    while b != 0:
        a, b = b, a % b
print(a)


# Time Complexity: O(n log M)
# Auxiliary Space Complexity: O(n)

# LCM Using Brute Force
a, b = map(int, input().split())

for i in range(max(a, b), (a * b) + 1):
    if (i % a == 0) and (i % b == 0):
        print(i)
        break

# Best Case TC: O(1)
# Worst Case TC: O(a * b)
# Auxiliary Space: O(1)


# Optimised LCM Using GCD for 2 numbers
a, b = map(int, input().split())
prod = a * b

while b != 0:
    a, b = b, a % b

gcd = a

lcm = prod // gcd
print(lcm)


# LCM of multiple numbers is correct using brute force
ls = list(map(int, input().split()))
a = ls[0]
for i in range(1, len(ls)):
    b = ls[i]
    for j in range(max(a, b), a * b + 1):
        if (j % a == 0) and (j % b == 0):
            a = j
            break
print(a)


# LCM of Multiple Numbers using Euclidean algorithm

ls = list(map(int, input().split()))
a = ls[0]
for i in range(1, len(ls)):
    b = ls[i]
    prod = a * b
    while b != 0:
        a, b = b, a % b
    gcd = a
    lcm = prod // gcd
    a = lcm
print(a)