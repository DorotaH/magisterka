import sys

lines = sys.stdin.readlines()
# (N, K) = map(int, lines[0].strip().split(" "))
(n, p) = map(int, lines[0].strip().split(" "))
arr = list(map(int, lines[1].strip().split(" ")))
arr.sort()
counter = {}
for a in arr:
    if a not in counter:
        counter[a] = 0
    counter[a] += 1
lower = max(arr[-1] - n + 1, 1)
a, b, c, d = lower - 1, -1, -1, 1 + arr[-1]


def check(val):
    pt = 0
    cnt = 0
    while pt < n and val >= arr[pt]:
        cnt += 1
        pt += 1
    if cnt >= p:
        return 1
    while cnt > 0:
        val += 1
        cnt -= 1
        if val in counter:
            cnt += counter[val]
        if cnt >= p:
            return 1
        if val >= arr[-1]:
            break
    return -1 if (cnt <= 0 or val < arr[-1]) else 0


exist = False
while d - 1 > a:
    mid = (a + d) // 2
    res = check(mid)
    if res == 1:
        d = mid
    elif res == -1:
        a = mid
    else:
        exist = True
        break

if exist:
    b = mid
    c = mid
    while a < b - 1:
        mid = (a + b) // 2
        res = check(mid)
        if res == 0:
            b = mid
        else:
            a = mid
    while d - 1 > c:
        mid = (c + d) // 2
        if check(mid) == 1:
            d = mid
        else:
            c = mid

if exist:
    print(c - b + 1)
    print(" ".join(map(str, range(b, 1 + c))))
else:
    print(0)
    print()
