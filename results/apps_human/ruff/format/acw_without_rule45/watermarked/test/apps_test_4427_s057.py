r, d, x = list(map(int, input().split()))

for _ in range(1, 11):
    x = r * x - d
    print(x)
