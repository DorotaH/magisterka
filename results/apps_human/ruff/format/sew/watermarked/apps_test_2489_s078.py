N = int(input())
A = list(map(int, input().split()))
A.sort()
M = 10**6 + 5
cnt = [0] * M
for x in A:
    if 0 != cnt[x]:
        cnt[x] = 2
        continue
    for i in range(x, M, x):
        cnt[i] += 1
ans = 0
for i in A:
    if 1 == cnt[i]:
        ans += 1
print(ans)
