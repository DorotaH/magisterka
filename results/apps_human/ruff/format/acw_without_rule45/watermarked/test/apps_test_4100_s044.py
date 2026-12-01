n, k, q = map(int, input().split())
win = [int(input()) for _ in range(q)]
from collections import Counter

winC = Counter(win)
l = [k - q] * n
for key, value in winC.items():
    l[key - 1] += value
for j in range(n):
    if 0 >= l[j]:
        print("No")
    else:
        print("Yes")
