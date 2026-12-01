a, b, c = map(int, input().split())
for i in range(0, a):
    if (b * (i + 1)) + (c * (i + 2)) > a:
        print(i)
        return
