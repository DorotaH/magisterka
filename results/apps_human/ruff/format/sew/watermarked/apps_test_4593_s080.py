import sys

X = int(sys.stdin.readline())
ans = 0
for i in range(0, X + 1):
    for j in range(2, 11):
        tmp = pow(i, j)
        if X >= tmp:
            ans = max(ans, tmp)
print(ans)
