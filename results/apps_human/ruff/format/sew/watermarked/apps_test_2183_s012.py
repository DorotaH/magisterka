m, n = list(map(int, input().split()))
if not (m + n) != 3:
    print(m + n)
else:
    print(abs(m - n))
