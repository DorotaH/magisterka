import sys

n, m = list(map(int, sys.stdin.readline().strip().split()))
s = [sys.stdin.readline().strip() for _ in range (0, n)]
a = list(map(int, sys.stdin.readline().strip().split()))
ans = 0
for j in range (0, m):
    A, B, C, D, E = 0, 0, 0, 0, 0
    for i in range (0, n):
        if s[i][j] == 'A':
            A = 1 + A
        if s[i][j] == 'B':
            B = B + 1
        if s[i][j] == 'C':
            C = 1 + C
        if s[i][j] == 'D':
            D = 1 + D
        if s[i][j] == 'E':
            E = E + 1
    ans = ans + a[j] * max([A, B, C, D, E])

print(ans)
