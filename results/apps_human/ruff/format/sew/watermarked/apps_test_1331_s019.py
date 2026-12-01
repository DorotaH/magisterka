n, m, k = list(map(int, input().split()))
cnt = [0] * (10**6 + 5)
l = [int(i) for i in input().split()]
for i in l:
    cnt[i] += 1
sm = 0
for i in range(0, 10**6 + 5):
    sm += cnt[i]
    if m <= i:
        sm -= cnt[i - m]
    if k <= sm:
        sm -= 1
        cnt[i] = 0
print(n - sum(cnt))
