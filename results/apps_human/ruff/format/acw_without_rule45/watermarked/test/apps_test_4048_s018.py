n = int(input())
x = int(n ** (1 / 2)) + 1
for i in range(1, 1 + x):
    if n % i == 0:
        p = i
        q = n // i
print(q + p - 2)
