import sys

n = int(input())

ans = []

if n == 1:
    print("1")
    return

for i in range(0, n // 2):
    for j in range(n // 2):
        if pow(i, j) <= n:
            ans.append(pow(i, j))

print(max(ans))
