"""
Problem: Given three positive integers L, R and P, print all multiples of P within the inclusive range [L, R].

Test cases

Input	        Expected output
10 20 3	        12 15 18
22 50 7	        28 35 42 49
11 30 5	        15 20 25 30
20 40 10	    20 30 40
2 10 3	        3 6 9
"""

# Brute Force
L, R, P = map(int, input().split())
for i in range(L, R + 1):
    if i % P == 0:
        print(i, end = ' ')

# Optimized Solution
L, R, P = map(int, input().split())

first = ((L + P - 1) // P) * P
for i in range(first, R + 1, P):
    print(i, end=' ')