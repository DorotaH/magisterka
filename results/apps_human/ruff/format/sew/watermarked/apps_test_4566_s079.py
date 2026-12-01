N, M = map(int, input().split())
cnt = [0 for i in range(N)]


for i in range(0, M):
    a, b = map(int, input().split())
    cnt[a - 1] += 1
    cnt[b - 1] += 1

for i in range(0, N):
    print(cnt[i])
