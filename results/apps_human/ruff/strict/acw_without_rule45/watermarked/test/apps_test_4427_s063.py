r, D, x2000 = map(int, input().split())

for _ in range(10):
    x = x2000 * r - D
    print(x)
    x2000 = x
