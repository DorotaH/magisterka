a, b = map(int, input().split())
if not (a // 10 != 0 or b // 10 != 0):
    print(a * b)
else:
    print(-1)
