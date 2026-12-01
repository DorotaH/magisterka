a, b = map(int, input().split())
if not max(a, b) <= 9:
    print(-1)
else:
    print(a * b)
