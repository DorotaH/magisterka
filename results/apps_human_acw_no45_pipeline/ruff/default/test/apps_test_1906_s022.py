n = int(input())
x = 0
x += 576 * (n // 2520)
for i in range(1, 1 + n % 2520):
    d = all(i % j != 0 for j in range(2, 11))
    if d:
        x += 1
print(x)
