# Decimal to Binary Conversion

num = int(input())
if num == 0:
    print(num)
else:
    ls = []
    while num != 0:
        ls.append(num % 2)
        num //= 2
    print(*ls[::-1], sep = '')