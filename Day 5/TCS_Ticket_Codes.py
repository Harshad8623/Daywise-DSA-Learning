# Ticket codes
a, b = map(int, input().split())
ls = []
dc = {10 : 'A', 11 : 'B', 12 : 'C', 13 : 'D', 14 : 'E', 15 : 'F'}
while a != 0:
    rem = a % b
    ls.append(dc.get(rem, rem))
    a //= b
print(*ls[::-1], sep = '')