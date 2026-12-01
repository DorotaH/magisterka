N = int(input())
A = list(map(int, input().split()))
a = list()
for i in range(0, N):
    a.append(A[i] - (i + 1))
a.sort()
ave = a[N // 2 - 1]
cnt1 = 0
cnt2 = 0
for i in range(0, N):
    cnt1 += abs(a[i] - ave)
for i in range(0, N):
    cnt2 += abs(a[i] - a[N // 2])
print((min(cnt1, cnt2)))
