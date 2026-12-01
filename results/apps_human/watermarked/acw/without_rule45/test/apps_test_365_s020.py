n, x = map(int, input().split())
a = list(map(int, input().split()))
k = sum(1 + a[i] for i in range(len(a) - 1))
k += a[len(a) - 1]
if not a or k == x:
    print('YES')
else:
    print('NO')
