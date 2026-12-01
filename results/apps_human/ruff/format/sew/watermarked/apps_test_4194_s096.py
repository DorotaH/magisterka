from numpy import cumsum

n, m = map(int, input().split())
l = list(map(int, input().split()))
l = cumsum(l)[-1]
if not n < l:
    print(n - l)
else:
    print("-1")
