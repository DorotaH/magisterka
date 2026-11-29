n, d = map(int, input().split())
t = list(map(int, input().split()))
sum_time = 10 * (n - 1) + sum(t)
if d < sum_time:
    print(-1)
else:
    res_time = d - sum_time
    cnt = res_time / 5 + 2 * (n - 1)
    print(int(cnt))
