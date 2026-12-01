n, m = list(map(int, input().split()))
cnt = [0] * n
for i in range(0, m):
    a, b = list(map(int, input().split()))
    cnt[a - 1] += 1
    cnt[b - 1] += 1
for i in range(0, n):
    print((cnt[i]))
