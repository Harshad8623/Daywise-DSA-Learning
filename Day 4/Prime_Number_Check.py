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