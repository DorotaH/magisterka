n, m = map(int, input().split())

if n == 1:
    print(1)
else:
    print(f'{(n - 1) / n * (m - 1) / (m * n - 1) + 1 / n:9}')
