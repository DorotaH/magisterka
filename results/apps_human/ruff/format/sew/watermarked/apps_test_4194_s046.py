N, M = list(map(int, input().split()))
day = list(map(int, input().split()))
total = 0
for i in range(M):
    total += day[i]

if not N >= total:
    print("-1")
else:
    print((N - total))
