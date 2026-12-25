# ================  1. Taking single input  ================
a = input()          # String
b = int(input())     # Integer
c = float(input())   # Float

# ================  2. Understanding split()  ================
# split() is used to break a string into smaller parts and store them in a list.
a = input().split()
print(a)

"""
Input : 10 20 30 40
Output : ['10', '20', '30', '40']
"""

# ================  3. Understanding map()  ================
# map() is used to apply a function to every element of an iterable.
a = ['10', '20', '30', '40']

b = list(map(int, a))
print(b)  # [10, 20, 30, 40]


# ================  4. Understanding the complete statement ================
ls = list(map(int, input().split()))

# You can also write the same logic without map().
a = input().split()
ls = []

for i in a:
    ls.append(int(i))

print(ls)

# ================  5. Taking two integers in a single line  ================
a, b = map(int, input().split())
print(a + b)

# Here, we don't need list() because we are directly storing the two values in separate variables.


# ================  6. Taking comma-separated input ================
ls = list(map(int, input().split(",")))


# ================  7. Taking array size and array elements  ================
n = int(input())
arr = list(map(int, input().split()))

print(sum(arr))

# ================  8. Taking elements on separate lines  ================
n = int(input())
arr = []

for i in range(n):
    arr.append(int(input()))

print(arr)


# ================  9. Taking multiple test cases  ================
t = int(input())

for i in range(t):
    a, b = map(int, input().split())
    print(a + b)


# ================  10. Taking 2D array or matrix input ================
rows, cols = map(int, input().split())

matrix = []

for i in range(rows):
    row = list(map(int, input().split()))
    matrix.append(row)

print(matrix)
"""
3 3
1 2 3
4 5 6
7 8 9


[[1, 2, 3], [4, 5, 6], [7, 8, 9]]
"""


# ================  11. Different ways to print a list  ================
arr = [10, 20, 30, 40]

print(arr)     # [10, 20, 30, 40]
print(*arr)    # 10 20 30 40
print(*arr, sep=",") # 10,20,30,40
print(*arr, sep="-") # 10-20-30-40
print(*arr, sep="") # 10203040
print(*arr, sep="\n") # Each element on a new line

"""
What is * in print?
It is called unpacking.

print(*arr)
It is equivalent to writing
print(10, 20, 30, 40)
"""

#  ================  12. Understanding sep and end   ================
# sep — Separator
# It decides what should be printed between multiple values.
print(10, 20, 30, sep="-")

# end — Ending
# It decides what should be printed at the end of a print() statement.
for i in range(1, 6):
    print(i, end=" ")


#  ================  13. Printing specific decimal places   ================
num = 10 / 3

print(f"{num:.2f}")   # 3.33
print(f"{num:.3f}")   # 3.333

#  ================      ================