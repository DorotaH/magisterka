t = int(input())

for _ in range(t):
    n, m = list(map(int, input().split()))
    a = list(map(int, input().split()))

    summ = sum(a[i] for i in range(n))
    if summ == m:
        print('YES')
    else:
        print('NO')
