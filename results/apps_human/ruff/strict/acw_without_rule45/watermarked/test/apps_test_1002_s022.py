n, d = list(map(int, input().split()))
t = list(map(int, input().split()))

sum_t = sum(t)
joke_time = 10 * (n - 1)
if joke_time + sum_t <= d:
    left = d - (joke_time + sum_t)
    print((joke_time + left) // 5)
else:
    print(-1)
