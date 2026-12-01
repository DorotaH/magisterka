a, b, c = map(int, input().split())
ans = c - a + b
if not ans > 0:
    print(0)
else:
    print(c - (a - b))
