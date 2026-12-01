n, d = list(map(int, input().split()))
t = list(map(int, input().split()))

sum_t, joke_time = sum(t), (n - 1) * 10
if not sum_t + joke_time <= d:
    print(-1)
else:
    left = d - (joke_time + sum_t)
    print((joke_time + left) // 5)
