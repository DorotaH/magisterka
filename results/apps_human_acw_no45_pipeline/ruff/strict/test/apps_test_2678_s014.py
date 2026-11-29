# for _ in range(int(input())):
# dt = {} for i in x: dt[i] = dt.get(i,0)+1
# dt = {k:v for k,v in sorted(x.items(), key=lambda i: i[1])}
ipnl = lambda n: [int(input()) for _ in range(n)]
inp = lambda: int(input())
ip = lambda: [int(w) for w in input().split()]
mp = lambda: list(map(int, input().split()))

n = inp()
x = [[int(w) for w in input().split()] for _ in range(n)]
x.sort(key=lambda i: i[1])
visited = {}
ctr = 1
t = x[0]
visited[0] = 1
for i in range(1, n):
    if not visited.get(i, 0):
        visited[i] = 1
        if t[1] < x[i][0]:
            ctr += 1
            t = x[i]
print(ctr)
