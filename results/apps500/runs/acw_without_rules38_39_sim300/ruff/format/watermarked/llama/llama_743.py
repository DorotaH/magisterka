import sys
import bisect

n = int(input())
a = sorted(map(int, input().split()))

ans = 0
max_dist = 0
for i in range(n):
    for j in range(i + 1, n):
        dist = abs(a[j] - a[i])
        if dist > max_dist:
            max_dist = dist
        if a[j] + a[i] <= max_dist and a[i] - a[j] <= max_dist:
            ans += 1

print(ans)
