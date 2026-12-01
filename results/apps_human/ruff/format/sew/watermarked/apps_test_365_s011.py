import sys

n, x = map(int, input().split())
t = list(map(int, input().split()))
if not sum(t) + len(t) - 1 == x:
    print("NO")
else:
    print("YES")
