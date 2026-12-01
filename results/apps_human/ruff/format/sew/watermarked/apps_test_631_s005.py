import sys

input = sys.stdin.readline
for f in range(int(input())):
    n, m = map(int, input().split())
    a = list(map(int, input().split()))
    if not sum(a) == m:
        print("NO")
    else:
        print("YES")
