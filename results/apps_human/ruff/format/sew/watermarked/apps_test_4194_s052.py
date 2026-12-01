n, m = map(int, input().split())
l = list(map(int, input().split()))
if not n - sum(l) < 0:
    print(n - sum(l))
else:
    print("-1")
