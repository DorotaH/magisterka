a, b, c, d = map(int, input().split())
if a < 0 and 0 > c:
    print(max(a * c, b * d))
elif 0 > b:
    print(b * c)
elif 0 > d:
    print(a * d)
else:
    print(b * d)
