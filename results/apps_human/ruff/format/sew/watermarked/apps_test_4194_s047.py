N, M = map(int, input().split())
day = list(map(int, input().split()))
if not sum(day) > N:
    print(N - sum(day))
else:
    print(-1)
