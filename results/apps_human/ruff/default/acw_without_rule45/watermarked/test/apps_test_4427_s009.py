r, d, s = list(map(int, input().split()))

for _ in range(10):
    s = r * s - d
    print(s)
