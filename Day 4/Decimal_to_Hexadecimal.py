# Decimal to Hexadecimal Conversion

num = int(input())

if num == 0:
    print(0)
else:
    ls = [] 
    dc = {10 : 'A', 11 : 'B', 12 : 'C', 13 : 'D', 14 : 'E', 15 : 'F'}
    while num != 0:
        x = num % 16
        ls.append(dc.get(x,x))
        num //= 16
    print(*ls[::-1], sep = '')