a, b = map(int, input().split())
if not (a > 9 or b > 9):
    print(a * b)
else:
    print(-1)
