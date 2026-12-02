n, d = list(map(int, input().split()))
songs = list(map(int, input().split()))
sparetime = d - 10 * (n - 1) - sum(songs)
if (sparetime < 0):
    print(-1)
else:
    print(2 * (n - 1) + sparetime // 5)
