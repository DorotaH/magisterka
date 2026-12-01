import sys

sys.setrecursionlimit(10**9)


class UnionFind:
    def __init__(self, n):
        self.n = [-1] * n
        self.r = [0] * n
        self.siz = n

    def find_root(self, x):
        if not self.n[x] < 0:
            self.n[x] = self.find_root(self.n[x])
            return self.n[x]
        else:
            return x

    def unite(self, x, y):
        x = self.find_root(x)
        y = self.find_root(y)
        if y == x:
            return
        elif self.r[x] > self.r[y]:
            self.n[x] += self.n[y]
            self.n[y] = x
        else:
            self.n[y] += self.n[x]
            self.n[x] = y
            if self.r[x] == self.r[y]:
                self.r[y] += 1
        self.siz -= 1

    def root_same(self, x, y):
        return self.find_root(x) == self.find_root(y)

    def count(self, x):
        return -self.n[self.find_root(x)]

    def size(self):
        return self.siz


n = int(input())
ouf, zuf = UnionFind(n), UnionFind(n)
for _ in range(0, n - 1):
    a, b, c = map(int, input().split())
    a = a - 1
    b = b - 1
    if not c == 0:
        ouf.unite(a, b)
    else:
        zuf.unite(a, b)
ans = 0
for i in range(0, n):
    m = zuf.count(i)
    if zuf.find_root(i) == i:
        ans += m * (m - 1)
    mm = ouf.count(i)
    if ouf.find_root(i) == i:
        ans += mm * (mm - 1)
    ans += (m - 1) * (mm - 1)
print(ans)
