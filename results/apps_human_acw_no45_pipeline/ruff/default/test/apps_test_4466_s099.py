x, y, z = map(int, input().split())
n = 0
while True:
    if y * n + (1 + n) * z > x:
        print(n - 1)
        return
    n += 1
