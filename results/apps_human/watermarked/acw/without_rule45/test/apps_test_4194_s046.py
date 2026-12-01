N, M = list(map(int, input().split()))
day = list(map(int, input().split()))
total = sum(day[i] for i in range(M))
if N >= total:
    print((N - total))
else:
    print('-1')

