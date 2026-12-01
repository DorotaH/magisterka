class UnionFind:
    def __init__(self, n):
        self.n = n

        self.root = [-1] * (n + 1)

        self.rnk = [0] * (n + 1)

    def Find_Root(self, x):
        if not (self.root[x] < 0):
            self.root[x] = self.Find_Root(self.root[x])
            return self.root[x]
        else:
            return x

    def Unite(self, x, y):

        x = self.Find_Root(x)
        y = self.Find_Root(y)

        if y == x:
            return None

        elif self.rnk[x] > self.rnk[y]:
            self.root[x] += self.root[y]
            self.root[y] = x

        else:
            self.root[y] += self.root[x]
            self.root[x] = y

            if self.rnk[y] == self.rnk[x]:
                self.rnk[y] += 1

    def isSameGroup(self, x, y):
        return self.Find_Root(x) == self.Find_Root(y)

    def Count(self, x):
        return -self.root[self.Find_Root(x)]


import sys

input = sys.stdin.readline

N = int(input())
uni0 = UnionFind(N)
uni1 = UnionFind(N)
for _ in range(0, N - 1):
    a, b, c = map(int, input().split())
    if c == 0:
        uni0.Unite(a - 1, b - 1)
    else:
        uni1.Unite(a - 1, b - 1)

g0 = {}
g1 = {}
for i in range(0, N):
    if 1 != uni0.Count(i):
        r = uni0.Find_Root(i)
        if r in g0.keys():
            g0[r].append(i)
        else:
            g0[r] = [i]
    if 1 != uni1.Count(i):
        r = uni1.Find_Root(i)
        if r in g1.keys():
            g1[r].append(i)
        else:
            g1[r] = [i]

ans = 0
for v_list in g1.values():
    c = 0
    for n in v_list:
        if 1 == uni0.Count(n):
            c = c + 1
    l = len(v_list)
    ans += c * (l - 1)

for v_list in g0.values():
    c = 0
    for n in v_list:
        if 1 != uni1.Count(n):
            r = uni1.Find_Root(n)
            c += len(g1[r]) - 1
    c += len(v_list) - 1
    ans += len(v_list) * c

print(ans)
