n, m = input().split()

n = int(n)
m = int(m)

L = []

least = n // m
remainder = n % m

for _ in range(m):
    L.append(least)

for i in range(m):
    x = "" if (i == m - 1) else " "
    if (remainder > 0):
        print(least + 1, end=x)
        remainder -= 1
    else:
        print(least, end=x)
