a, b = map(int, input().split())

if not (1 <= a <= 9 and 1 <= b <= 9):
    print(-1)
else:
    print(a * b)
