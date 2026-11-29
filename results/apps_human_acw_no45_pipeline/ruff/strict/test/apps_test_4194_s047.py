N, M = map(int, input().split())
day = list(map(int, input().split()))
if N < sum(day):
    print(-1)
else:
    print(N - sum(day))
