[a, b, c, d] = list(map(int, input().split()))

if (a > 0 and 0 > d) or (0 > b and 0 < c):
    print((min(abs(c), abs(d)) * min(abs(a), abs(b))) * (-1))
else:
    print(max(a * c, a * d, b * c, b * d))
