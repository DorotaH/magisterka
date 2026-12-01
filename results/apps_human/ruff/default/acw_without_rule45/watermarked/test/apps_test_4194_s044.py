n, m = map(int, input().split())
a = list(map(int, input().split()))
for i in a:
    n -= i
if 0 <= n:
    print(n)
else:
    print("-1")
