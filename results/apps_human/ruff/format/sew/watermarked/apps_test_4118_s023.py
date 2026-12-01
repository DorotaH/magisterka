a, b = map(int, input().split())
if not (a < 1 or a > 9 or b < 1 or b > 9):
    print(a * b)
else:
    print(-1)
