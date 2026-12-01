N, M = map(int, input().split())
m = sum(list(map(int, input().split())))
if 0 <= N - m:
    print(N - m)
else:
    print("-1")
