num = int(input())

if num < 0:
    print("Negative Numbers are Not prime Number")
elif num == 0 or num == 1:
    print(f"{num} is Not Prime Number")
else:
    for i in range(2, num):
        if num % i == 0:
            print(f"{num} is Not Prime Number")
            break
    else:
        print(f"{num} is Prime Number")



num = int(input())

if num < 0:
    print("Negative Numbers are Not prime Number")
elif num == 0 or num == 1:
    print(f"{num} is Not Prime Number")
else:
    for i in range(2, num // 2 + 1):
    # why to use +1 ? ---> Why do we use + 1?
    # The largest possible positive factor of a number, excluding itself, is at most num // 2. 
    # For example, factors of 12 are: (1, 2, 3, 4,6, 12) We need to include 6 in our checking range.
        if num % i == 0:
            print(f"{num} is Not Prime Number")
            break
    else:
        print(f"{num} is Prime Number")


import math
num = int(input())

if num < 0:
    print("Negative Numbers are Not prime Number")
elif num == 0 or num == 1:
    print(f"{num} is Not Prime Number")
else:
    for i in range(2, math.isqrt(num)+1):
        if num % i == 0:
            print(f"{num} is Not Prime Number")
            break
    else:
        print(f"{num} is Prime Number")