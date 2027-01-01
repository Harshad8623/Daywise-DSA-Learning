import math
num = int(input("Enter a Number : "))
count = 0
for i in range(2, num + 1):
    for j in range(2, math.isqrt(i) + 1):
        if i % j == 0:
            break
    else:
        print(i, end = ' ')
        count += 1
print(f"\n{count}")

# Sieve of Eratosthenes : It is an efficient algorithm used to find all prime numbers from 1 to N.
# In the Sieve algorithm, we initially assume that every number from 2 to N is prime and then remove the multiples of prime numbers.
"""
Why do we start from i * i?
Suppose i = 5.

Multiples of 5 are:
Multiple	Status
5 × 2 = 10	Already removed by 2
5 × 3 = 15	Already removed by 3
5 × 4 = 20	Already removed by 2
5 × 5 = 25	Start removing from here
5 × 6 = 30	Continue
Therefore, starting from i * i avoids unnecessary work.
"""
import math
num = int(input())

if num < 2:
    print(0)
else:
    prime = [True] * (num + 1)          # we can use prime = [True for _ in range(n + 1)]
    prime[0] = prime[1] = False

    for i in range(2, math.isqrt(num) + 1):
        if prime[i]:
            for j in range(i * i, num + 1, i):
                prime[j] = False

    count = 0

    for index, value in enumerate(prime):
        if value:
            print(index, end=" ")
            count += 1

    print(f"\n{count}")

# Time Complexity: O(n log log n)
# Space Complexity: O(n)


# Using While loop
def sieve_of_eratosthenes(n: int) -> list[int]:
    if n < 2:
        return []

    # 1. Initialize boolean array where index represents the number
    primes = [True] * (n + 1)
    primes[0] = primes[1] = False

    # 2. Outer while loop checks numbers up to sqrt(n)
    p = 2
    while p * p <= n:
        if primes[p]:
            # 3. Inner while loop marks all multiples of p starting from p*p
            multiple = p * p
            while multiple <= n:
                primes[multiple] = False
                multiple += p
        p += 1

    # 4. Collect all remaining prime numbers using a while loop
    result = []
    num = 2
    while num <= n:
        if primes[num]:
            result.append(num)
        num += 1

    return result

# Example usage:
print(sieve_of_eratosthenes(30))
# Output: [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
