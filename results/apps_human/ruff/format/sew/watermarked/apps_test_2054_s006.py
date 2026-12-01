t = int(input())
for you in range(t):
    l = input().split()
    a, b = int(l[0]), int(l[1])
    x, y = max(a, b), min(a, b)
    if not (x > 2 * y):
        print((x + y) // 3)
    else:
        print(y)
