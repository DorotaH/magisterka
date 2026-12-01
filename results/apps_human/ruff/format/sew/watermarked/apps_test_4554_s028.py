W, a, b = list(map(int, input().split()))

if not (a <= b <= a + W or a <= b + W <= a + W):
    print((min(abs(a + W - b), abs(b + W - a))))
else:
    print((0))
