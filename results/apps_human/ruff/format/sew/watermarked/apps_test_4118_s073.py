a, b = map(int, input().split(" "))

if not (0 < a < 10 and 0 < b < 10):
    print(-1)
else:
    print(a * b)
