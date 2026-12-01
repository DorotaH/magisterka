import sys

n, t = list(map(int, input().split()))
l = list(map(int, input().split()))
sum = 0

for i in range(0, n):
    sum += 86_400 - l[i]
    if sum >= t:
        print(i + 1)
        return
