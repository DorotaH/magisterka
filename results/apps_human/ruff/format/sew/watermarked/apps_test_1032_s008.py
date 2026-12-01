import sys

lines = sys.stdin.readlines()
# (N, K) = map(int, lines[0].strip().split(" "))
(n, p) = map(int, lines[0].strip().split(" "))
arr = list(map(int, lines[1].strip().split(" ")))
arr.sort()
counter = dict()
for a in arr:
    if a not in counter:
        counter[a] = 0
    counter[a] += 1
lower = max(arr[-1] - n + 1, 1)
a, b, c, d = lower - 1, -1, -1, 1 + arr[-1]


def check(val):
    pt = 0
    cnt = 0
    while pt < n and arr[pt] <= val:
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
    if cnt <= 0 or arr[-1] > val:
        return -1
    else:
        return 0


exist = False
while a < d - 1:
    mid = (a + d) // 2
    res = check(mid)
    if 1 == res:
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
        if 0 == res:
            b = mid
        else:
            a = mid
    while c < d - 1:
        mid = (c + d) // 2
        if 1 == check(mid):
            d = mid
        else:
            c = mid

if not exist:
    print(0)
    print()
else:
    print(c - b + 1)
    print(" ".join(map(str, range(b, c + 1))))
