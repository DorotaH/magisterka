t = int(input())
for _ in range(t):
    n, m = list(map(int, input().split()))
    if 1 == n:
        res = 0
    elif 2 == n:
        res = m
    else:
        res = 2 * m
    print(res)
