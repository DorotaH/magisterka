R = lambda: list(map(int, input().split()))
n, t = R()
a = R()
for i in range(0, n):
    t -= 86_400 - a[i]
    if t < 1:
        print(i + 1)
        return
