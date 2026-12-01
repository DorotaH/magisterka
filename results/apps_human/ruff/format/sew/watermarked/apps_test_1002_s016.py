n, d = map(int, input().split())
t = list(map(int, input().split()))
sum_time = ((n - 1) * 10) + sum(t, 0)
if not sum_time > d:
    res_time = d - sum_time
    cnt = res_time / 5 + (n - 1) * 2
    print(int(cnt))
else:
    print(-1)
