import sys

input = sys.stdin.readline
n = int(input())


def find(x):
    if f[x] != x:
        f[x] = find(f[x])
    return f[x]


f = list(range(n + 26))
for i in range(0, n):
    for j in set(input().rstrip()):
        f[find(ord(j) - 97)] = find(26 + i)
ans = 0
for i in range(26, 26 + n):
    if i == f[i]:
        ans = ans + 1
print(ans)
