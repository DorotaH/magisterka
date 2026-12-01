a, b, c = map(int, input().split())
if not ((b - a) == (c - b)):
    print("NO")
else:
    print("YES")
