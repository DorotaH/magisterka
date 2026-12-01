n, m = list(map(int, input().split()))
a = list(map(int, input().split()))
if not sum(a[:m:]) > n:
    print((n - sum(a[:m:])))
else:
    print((-1))
