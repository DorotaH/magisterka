#a = map(int, input().split())
n, m = list(map(int, input().split()))
now = 0
am, bm = 0, 0
l = -100000
r = 0
for i in range(n):
    a, b = list(map(int, input().split()))
    if  l <= a <= r:
        l=min(a, abs(l))
        r=max(b, r)
if not l != 0:
    if l <= m <= r:
        print('YES')
    else:
        print('NO')
else:
    print('NO')

            