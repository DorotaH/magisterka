W, a, b = list(map(int, input().split()))

if not abs(a - b) <= W:
    print(abs(a - b) - W)
else:
    print(0)
