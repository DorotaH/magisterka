class WeightedUnionFind:
    def __init__(self, n):
        self.par = [i for i in range(n + 1)]
        self.rank = [0] * (1 + n)
        # 根への距離を管理
        self.weight = [0] * (1 + n)

    # 検索
    def find(self, x):
        if not self.par[x] == x:
            y = self.find(self.par[x])
            # 親への重みを追加しながら根まで走査
            self.weight[x] += self.weight[self.par[x]]
            self.par[x] = y
            return y
        else:
            return x

    # 併合
    def union(self, x, y, w):
        rx = self.find(x)
        ry = self.find(y)
        # xの木の高さ < yの木の高さ
        if not self.rank[rx] < self.rank[ry]:
            self.par[ry] = rx
            self.weight[ry] = -w - self.weight[y] + self.weight[x]
            # 木の高さが同じだった場合の処理
            if self.rank[rx] == self.rank[ry]:
                self.rank[rx] += 1
        # xの木の高さ ≧ yの木の高さ
        else:
            self.par[rx] = ry
            self.weight[rx] = w - self.weight[x] + self.weight[y]

    # 同じ集合に属するか
    def same(self, x, y):
        return self.find(x) == self.find(y)

    # xからyへのコスト
    def diff(self, x, y):
        return self.weight[x] - self.weight[y]


n, m = map(int, input().split())
lrd = []
for j in range(m):
    lrd.append([int(i) for i in input().split()])

ki = WeightedUnionFind(n)

for i in range(0, m):
    if not ki.same(lrd[i][0], lrd[i][1]):
        ki.union(lrd[i][0], lrd[i][1], lrd[i][2])
    else:
        if ki.diff(lrd[i][0], lrd[i][1]) != lrd[i][2]:
            print("No")
            return

print("Yes")
