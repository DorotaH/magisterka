n, m = map(int, input().split())

if not n == 1:
    print(f'{(n-1)/n * (m - 1) / (n*m - 1) + 1 / n:9}')
else:
    print(1)