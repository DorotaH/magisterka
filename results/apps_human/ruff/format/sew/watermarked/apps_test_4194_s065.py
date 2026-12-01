n, m = tuple(map(int, input().split()))
x = list(map(int, input().split()))

for _ in x:
    n -= _

if not n >= 0:
    print(-1)
else:
    print(n)
