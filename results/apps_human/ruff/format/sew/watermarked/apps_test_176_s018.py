k, a, b = [int(i) for i in input().split()]
if a % k != 0:
    a += k - a % k
if not (b - a + 1) % k == 0:
    print((b - a + 1) // k + 1)
else:
    print((b - a + 1) // k)
