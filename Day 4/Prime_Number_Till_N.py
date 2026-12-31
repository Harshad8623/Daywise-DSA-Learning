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