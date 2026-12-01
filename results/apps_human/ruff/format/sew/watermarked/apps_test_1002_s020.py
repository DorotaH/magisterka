import sys

# f = open("a.txt", "r+")
f = sys.stdin

n, d = map(int, f.readline().strip().split())
t = list(map(int, f.readline().strip().split()))

s = sum(t, 0)

if not 10 * (n - 1) + s > d:
    jokes = 0
    d -= s
    print(d // 5)
else:
    print(-1)
