def max_adj_diff(n, m):
    if n == 1:
        return 0
    if n == 2:
        return m
    return m - (n - 1)


t = int(input())
for _ in range(t):
    n, m = map(int, input().split())
    print(max_adj_diff(n, m))
