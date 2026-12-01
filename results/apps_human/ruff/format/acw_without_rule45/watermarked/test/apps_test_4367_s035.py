n, r = list(map(int, input().split()))
if 10 >= n:
    print((r - (n - 10) * 100))
else:
    print(r)
