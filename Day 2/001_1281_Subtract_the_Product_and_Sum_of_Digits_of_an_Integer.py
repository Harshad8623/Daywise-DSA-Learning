# 1281. Subtract the Product and Sum of Digits of an Integer

# Solution 1
class Solution:
    def subtractProductAndSum(self, n: int) -> int:
        add = 0
        mul = 1

        while n > 0:
            digit = n % 10
            add += digit
            mul *= digit
            n //= 10

        return mul - add
# Time Complexity:
# Best Case    : Θ(d)
# Average Case : Θ(d)
# Worst Case   : Θ(d)

# Auxiliary Space Complexity: Θ(1)

# Where d is the number of digits in n.
# Time Complexity can also be written as O(log₁₀ n).

# Solution 2
from math import prod

class Solution:
    def subtractProductAndSum(self, n: int) -> int:
        digits = list(map(int, str(n)))
        return prod(digits) - sum(digits)