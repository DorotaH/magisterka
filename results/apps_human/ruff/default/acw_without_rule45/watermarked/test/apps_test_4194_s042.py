n, m = list(map(int, input().split()))
a = list(map(int, input().split()))
for i in a:
    n -= i
    if 0 > n:
        break
if 0 > n:
    print((-1))
else:
    print(n)
