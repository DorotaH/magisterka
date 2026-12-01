(n, d) = list(map(int, input().split()))
songs = list(map(int, input().split()))

time_used = sum(songs, 0) + ((n - 1) * 10)
if not (time_used > d):
    print((d - time_used) // 5 + 2 * (n - 1))
else:
    print(-1)
