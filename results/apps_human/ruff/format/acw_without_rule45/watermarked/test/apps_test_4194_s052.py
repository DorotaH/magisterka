n, m = map(int, input().split())
l = list(map(int, input().split()))
if 0 > n - sum(l):
    print("-1")
else:
    print(n - sum(l))
