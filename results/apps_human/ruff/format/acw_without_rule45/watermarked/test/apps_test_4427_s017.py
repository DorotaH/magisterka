r, D, x2000 = map(int, input().split())

x = x2000 * r - D

for _ in range(1, 1 + 10):
    print(x)
    x = r * x - D
