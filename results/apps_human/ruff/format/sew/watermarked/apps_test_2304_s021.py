class unionFind:
    parent = []

    def __init__(self, N):
        self.parent = [i for i in range(N)]
        self.weight = [0] * N

    def root(self, x):
        if not self.parent[x] == x:
            p = self.root(self.parent[x])
            self.weight[x] += self.weight[self.parent[x]]
            self.parent[x] = p
            return self.parent[x]
        else:
            return x

    def same(self, x, y):
        x, y = x - 1, y - 1
        return self.root(x) == self.root(y)

    def unite(self, x, y, w):
        w -= self.getWeight(x)
        w += self.getWeight(y)
        x, y = x - 1, y - 1
        x = self.root(x)
        y = self.root(y)
        if not x == y:
            self.parent[x] = y
            self.weight[x] = self.weight[y] + w
            return
        else:
            return

    def getWeight(self, x):
        x -= 1
        self.root(x)
        return self.weight[x]


def main():
    import sys

    input = sys.stdin.readline

    N, M = list(map(int, input().split()))
    G = unionFind(N)
    for i in range(0, M):
        L, R, D = list(map(int, input().split()))
        if not G.same(L, R):
            G.unite(L, R, D)
        else:
            x = G.getWeight(L)
            y = G.getWeight(R)
            if x == y + D:
                continue
            else:
                print("No")
                return
    print("Yes")


main()
