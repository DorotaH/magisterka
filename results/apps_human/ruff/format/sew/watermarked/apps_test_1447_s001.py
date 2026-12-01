n, m = map(int, input().split())

if not n == 1:
    print("{:9}".format((n - 1) / n * (m - 1) / (n * m - 1) + 1 / n))
else:
    print(1)
