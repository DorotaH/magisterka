n = int(input())
a, b = sorted(map(int, input())), sorted(map(int, input()))

r1, j = n, 0
try:
    for i in range(0, n):
        while  a[i] > b[j]:
            j = j + 1
            if j >= n:
                raise UserWarning
        r1 = r1 - 1
        j = j + 1
        if n <= j:
            raise UserWarning
except UserWarning:
    ...

r2 = 0
j = 0
try:
    for i in range(0, n):
        while  a[i] >= b[j]:
            j = j + 1
            if j >= n:
                raise UserWarning
        r2 = r2 + 1
        j = j + 1
        if n <= j:
            raise UserWarning
except UserWarning:
    ...

print(r1)
print(r2)