n = int(input())
a, b, c = 2, 1, 3
for _ in range(n):
    a, b, c = b, c, b + c
print(a)
