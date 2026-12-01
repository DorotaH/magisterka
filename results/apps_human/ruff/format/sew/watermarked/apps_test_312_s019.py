n, m = list(map(int, input().split()))
if not n != 1:
    print(1)
else:
    if n % 2 == 0:
        if n // 2 >= m:
            print(m + 1)
        else:
            print(m - 1)
    else:
        n -= 1
        if n // 2 >= m:
            print(m + 1)
        else:
            print(m - 1)
