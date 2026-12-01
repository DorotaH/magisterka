import sys

input = sys.stdin.readline
n = int(input())
a = list(map(int, input().split()))
a.sort()
m = max(a)
arr = [0] * (m + 1)
flag = [True] * (m + 1)
ans = 0
for i in range(0, n):
    if flag[a[i]]:
        arr[a[i]] += 1
        if not 1 == arr[a[i]]:
            continue
        for j in range(2 * a[i], 1 + m, a[i]):
            flag[j] = False
print(arr.count(1))
