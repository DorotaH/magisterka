n, m = list(map(int, input().split()))
if n != 1:
    if n % 2 != 0:
        n -= 1
    if n // 2 >= m:
        print(1 + m)
    else:
        print(m - 1)
else:
    print(1)
