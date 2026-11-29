pref = [2]
for i in range(2, 30000):
    pref.append(i * 3 - 1)
    pref[-1] += pref[-2]
t = int(input())

for _ in range(t):
    n = int(input())
    cnt = 0
    while (1 < n):
        l = 0
        r = 30000
        while (r - l > 1):
            mid = (l + r) // 2
            if (pref[mid] > n):
                r = mid
            else:
                l = mid
        n -= pref[l]
        cnt += 1
    print(cnt)
