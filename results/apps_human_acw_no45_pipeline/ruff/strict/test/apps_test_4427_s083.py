r, d, x = map(int, input().split())
tmp = x
for _ in range(10):
    print(tmp * r - d)
    tmp = tmp * r - d
