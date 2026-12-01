n, m = map(int, input().split())
l = list(map(int, input().split()))
print("-1" if sum(l, 0) > n else n - sum(l, 0))
