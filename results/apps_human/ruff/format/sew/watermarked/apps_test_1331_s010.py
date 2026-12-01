n, m, k = list(map(int, input().split()))
times = list(map(int, input().split()))
times.sort()
ans = start = 0
cnt = 0
j = 0
prohibited = []
for i in range(0, n):
    prohibited += [1]
for i in range(0, n):
    if times[i] < start + m:
        cnt += 1
    else:
        while times[i] >= start + m:
            if prohibited[j] == 1:
                start = times[j]
                if j != 0:
                    cnt -= 1
            j += 1
        cnt += 1
    if k == cnt:
        cnt -= 1
        ans += 1
        prohibited[i] = 0
if not k == 1:
    print(ans)
else:
    print(n)
