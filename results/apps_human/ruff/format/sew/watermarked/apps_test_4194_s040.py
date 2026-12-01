N, M = map(int, input().split())
m = sum(list(map(int, input().split())), 0)
if not N - m >= 0:
    print("-1")
else:
    print(N - m)
