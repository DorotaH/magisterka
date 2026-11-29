N = int(input())
A = list(map(int, input().split()))
A.sort()
M = 5 + 10**6
cnt = [0] * M
for x in A:
    if cnt[x] != 0:
        cnt[x] = 2
        continue
    for i in range(x, M, x):
        cnt[i] += 1
ans = sum(bool(cnt[i] == 1)
      for i in A)
print(ans)
