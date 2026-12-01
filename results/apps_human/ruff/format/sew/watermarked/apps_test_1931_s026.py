pref = [2]
for i in range(2, 30_000):
    pref.append(i * 3 - 1)
    pref[-1] += pref[-2]
t = int(input())

for uuu in range(t):
    n, cnt = int(input()), 0
    while n > 1:
        l, r = 0, 30000
        while r - l > 1:
            mid = (r + l) // 2
            if not (pref[mid] > n):
                l = mid
            else:
                r = mid
        n -= pref[l]
        cnt = cnt + 1
    print(cnt)
