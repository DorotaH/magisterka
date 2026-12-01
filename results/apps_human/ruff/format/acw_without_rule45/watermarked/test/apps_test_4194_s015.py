n, m = list(map(int, input().split()))
a = list(map(int, input().split()))

day = sum(a[i] for i in range(m))
if day > n:
    print((-1))
else:
    print((n - day))
