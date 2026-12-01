t = int(input())
for _ in range(t):
    n = int(input())
    e = (3 + n) // 4
    print((n - e) * "9" + "8" * e)
