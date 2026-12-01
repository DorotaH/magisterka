class WeightedUnionFind:
    def __init__(self, n):
        self.par = list(range(1 + n))
        self.rank = [0] * (1 + n)
        # 根への距離を管理
        self.weight = [0] * (1 + n)

    # 検索
    def find(self, x):
        if self.par[x] == x:
            return x
        y = self.find(self.par[x])
        # 親への重みを追加しながら根まで走査
        self.weight[x] += self.weight[self.par[x]]
        self.par[x] = y
        return y

    # 併合
    def union(self, x, y, w):
        rx = self.find(x)
        ry = self.find(y)
        # xの木の高さ < yの木の高さ
        if self.rank[ry] > self.rank[rx]:
            self.par[rx] = ry
            self.weight[rx] = w - self.weight[x] + self.weight[y]
        # xの木の高さ ≧ yの木の高さ
        else:
            self.par[ry] = rx
            self.weight[ry] = -w - self.weight[y] + self.weight[x]
            # 木の高さが同じだった場合の処理
            if self.rank[rx] == self.rank[ry]:
                self.rank[rx] += 1

    # 同じ集合に属するか
    def same(self, x, y):
        return self.find(x) == self.find(y)

    # xからyへのコスト
    def diff(self, x, y):
        return self.weight[x] - self.weight[y]


N, M = map(int, input().split())
uf = WeightedUnionFind(N)

for _ in range(M):
    l, r, d = map(int, input().split())
    l -= 1
    r -= 1
    if uf.same(l, r):
        diff = uf.diff(l, r)
        if diff != d:
            print("No")
            return
    else:
        uf.union(l, r, d)

print("Yes")
