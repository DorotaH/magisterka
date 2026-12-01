a, b, x = map(int, input().split())
for _ in range(10):
    x = a * x - b
    print(x)
