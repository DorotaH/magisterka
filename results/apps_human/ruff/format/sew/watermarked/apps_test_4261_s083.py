a, b, c = list(map(int, input().split()))
ans = c - (a - b)
if not (ans < 0):
    print(ans)
else:
    print((0))
