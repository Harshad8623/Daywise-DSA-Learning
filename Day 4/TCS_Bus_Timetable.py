# TCS - Bus Timetable
# In this Solution You will learn GCD and LCM/HCF of Multiple Numbers

def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a


def lcm(a, b):
    return (a * b) // gcd(a, b)


times = list(map(int, input().split()))

gcd_result = lcm_result = times[0]

for i in range(1, len(times)):
    gcd_result = gcd(gcd_result, times[i])
    lcm_result = lcm(lcm_result, times[i])

print(gcd_result, lcm_result)

# n = Number of buses
# M = Maximum bus timing

# Time Complexity: O(n * log(M + 1))
# Auxiliary Space Complexity: O(1)
# Input Space Complexity: O(n)
from math import gcd, lcm
times = list(map(int, input().split()))
print(gcd(*times), lcm(*times))
