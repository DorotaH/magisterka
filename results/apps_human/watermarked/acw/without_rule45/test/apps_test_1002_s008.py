(n, d) = list(map(int, input().split()))
songs = list(map(int, input().split()))

time_used = sum(songs) + 10 * (n - 1)
if (d < time_used):
    print(-1)
else:
    print((d - time_used) // 5 + 2 * (n - 1))
