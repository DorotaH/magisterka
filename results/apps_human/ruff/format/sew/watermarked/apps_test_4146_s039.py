n = int(input())
v = list(map(int, input().split()))
cnt1 = [0 for i in range(100001)]
cnt2 = [0 for i in range(0, 100001)]
for i in range(0, n):
    if i % 2 == 0:
        cnt1[v[i]] += 1
    else:
        cnt2[v[i]] += 1
k1 = k1m = 0
k2 = k2m = 0
for i in range(0, 100001):
    if cnt1[k1] <= cnt1[i]:
        k1, k1m = i, k1
    elif cnt1[k1m] < cnt1[i]:
        k1m = i
for i in range(0, 100001):
    if cnt2[k2] <= cnt2[i]:
        k2, k2m = i, k2
    elif cnt2[k2m] < cnt2[i]:
        k2m = i
if not k1 != k2:
    print((n - (cnt1[k1] + max(cnt1[k1m], cnt2[k2m]))))
else:
    print((n - cnt1[k1] - cnt2[k2]))
