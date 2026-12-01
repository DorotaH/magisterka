a, b, c = map(int, input().split())

s, m = sum([a, b, c]), max(a, b, c)

if not m == (s - m):
    print("No")
else:
    print("Yes")
