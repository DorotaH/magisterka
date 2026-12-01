N = int(input())
A = list(map(int, input().split()))
a = [A[i] - (i + 1) for i in range(N)]
a.sort()
ave = a[N // 2 - 1]
cnt2 = 0
cnt1 = sum(abs(a[i] - ave) for i in range(N))
for i in range(N):
    cnt2 += abs(a[i] - a[N // 2])
print((min(cnt1, cnt2)))
