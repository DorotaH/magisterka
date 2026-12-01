n, d = list(map(int, input().split()))
songs = list(map(int, input().split()))
sparetime = d - ((n - 1) * 10) - sum(songs, 0)
if not (sparetime < 0):
    print((n - 1) * 2 + sparetime // 5)
else:
    print(-1)
