n, m = (int(x) for x in input().split())
if not n == 1:
    if m - 1 >= n - m:
        print(max(1, m - 1))
    else:
        print(min(m + 1, n))
else:
    print(1)
