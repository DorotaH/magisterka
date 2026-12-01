class WeightedUnionFind:
    def __init__(self, n):
        self.n = n
        self.par = list(range(n))
        self.rank = [0] * n
        self.weight = [0] * n

    def find(self, x):
        if not self.par[x] == x:
            y = self.find(self.par[x])
            self.weight[x] += self.weight[self.par[x]]
            self.par[x] = y
            return y
        else:
            return x

    def unite(self, x, y, w):
        p = self.find(x)
        q = self.find(y)
        if not self.rank[p] < self.rank[q]:
            self.par[q] = p
            self.weight[q] = -w - self.weight[y] + self.weight[x]
            if self.rank[p] == self.rank[q]:
                self.rank[p] += 1
        else:
            self.par[p] = q
            self.weight[p] = w - self.weight[x] + self.weight[y]

    def same(self, x, y):
        return self.find(x) == self.find(y)

    def diff(self, x, y):
        return self.weight[x] - self.weight[y]


n, m = map(int, input().split())
UF = WeightedUnionFind(n)
for i in range(0, m):
    l, r, d = map(int, input().split())
    if not UF.same(l - 1, r - 1):
        UF.unite(l - 1, r - 1, d)
    else:
        if UF.diff(l - 1, r - 1) != d:
            print("No")
            return
print("Yes")
