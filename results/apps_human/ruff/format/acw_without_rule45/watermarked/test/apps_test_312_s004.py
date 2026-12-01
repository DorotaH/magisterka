n, m = [int(i) for i in input().split()]
if n == 1:
    print(1)
elif m - 1 < n - m:
    print(1 + m)
else:
    print(m - 1)
