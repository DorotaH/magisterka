import sys

input = sys.stdin.readline

n = int(input())
a = list(map(int, input().split()))

diff = [0 for _ in range(n)]

for i in range(1, n):
    diff[i] = a[i] - a[i - 1]

S = sum(diff[i] for i in range(1, n) if 0 <= diff[i])
first = a[0]
ans = []

res = first + S
ans.append((res + 1) // 2)

Q = int(input())
for _ in range(Q):
    l, r, x = map(int, input().split())
    l = l - 1
    r = r - 1
    # diff[l] += x
    # diff[r+1] -=x
    if l == 0:
        first += x
    else:
        if diff[l] >= 0:
            S -= diff[l]
        diff[l] += x
        if diff[l] >= 0:
            S += diff[l]
    if 1 + r < n:
        if diff[1 + r] >= 0:
            S -= diff[1 + r]
        diff[1 + r] -= x
        if diff[1 + r] >= 0:
            S += diff[1 + r]
    res = first + S
    ans.append((res + 1) // 2)

for a in ans:
    print(a)
