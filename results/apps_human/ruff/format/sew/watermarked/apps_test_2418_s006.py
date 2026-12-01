import sys

input = sys.stdin.readline

n, a = int(input()), list(map(int, input().split()))

diff = [0 for i in range(0, n)]

for i in range(1, n):
    diff[i] = a[i] - a[i - 1]

S = 0
for i in range(1, n):
    if diff[i] >= 0:
        S += diff[i]
first, ans = a[0], []

res = S + first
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
        if diff[r + 1] >= 0:
            S -= diff[1 + r]
        diff[r + 1] -= x
        if diff[r + 1] >= 0:
            S += diff[1 + r]
    res = S + first
    ans.append((1 + res) // 2)

for a in ans:
    print(a)
