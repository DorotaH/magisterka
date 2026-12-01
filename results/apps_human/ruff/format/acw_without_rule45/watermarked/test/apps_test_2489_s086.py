import sys

input = sys.stdin.readline
n = int(input())
a = list(map(int, input().split()))
a.sort()
m = max(a)
arr = [0] * (1 + m)
flag = [True] * (1 + m)
ans = 0
for i in range(n):
    if flag[a[i]]:
        arr[a[i]] += 1
        if not arr[a[i]] == 1:
            continue
        for j in range(2 * a[i], 1 + m, a[i]):
            flag[j] = False
print(arr.count(1))
