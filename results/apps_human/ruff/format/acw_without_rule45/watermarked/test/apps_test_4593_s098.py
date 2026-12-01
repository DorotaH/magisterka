import sys

n = int(input())

ans = []

if n == 1:
    print("1")
    return

for i in range(n // 2):
    ans.extend(i**j for j in range(n // 2) if i**j <= n)
print(max(ans))
