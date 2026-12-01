n, m = [int(i) for i in input().split()]
if not n == 1:
    if n - m > m - 1:
        print(m + 1)
    else:
        print(m - 1)
else:
    print(1)
