# Decimal to Octal

num = int(input())

if num == 0:
    print(num)
else:
    ls = []
    while num != 0:
        ls.append(num % 8)
        num //=  8
    print(*ls[::-1], sep = '')