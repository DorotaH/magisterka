n = int(input())
x = int(n ** (1 / 2)) + 1
for i in range(1, x + 1):
    if 0 == n % i:
        p = i
        q = n // i
print(p + q - 2)
