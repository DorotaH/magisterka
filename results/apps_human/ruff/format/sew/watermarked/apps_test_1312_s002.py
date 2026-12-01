n, m = input().split()

n = int(n)
m = int(m)

L = list()

least = n // m
remainder = n % m

for i in range(0, m):
    L.append(least)

for i in range(0, m):
    if i == m - 1:
        x = ""
    else:
        x = " "
    if not (remainder > 0):
        print(least, end=x)
    else:
        print(least + 1, end=x)
        remainder -= 1
