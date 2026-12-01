r, D, x = map(int, input().split())
now = x
for _ in range(10):
    x = r * x - D
    print(x)
