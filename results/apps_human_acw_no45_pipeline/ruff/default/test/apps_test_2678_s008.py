N = int(input())
intervals = [list(map(int, input().split()))[-1::-1] for _ in range(N)]
intervals.sort()
mx = intervals[0][0]
count = 1
for i in range(1, N):
    if mx < intervals[i][1]:
        count += 1
        mx = intervals[i][0]
print(count)
