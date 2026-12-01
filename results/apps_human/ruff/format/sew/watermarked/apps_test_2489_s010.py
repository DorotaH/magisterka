import math

ini = lambda: int(input())
inm, inl = lambda: map(int, input().split()), lambda: list(map(int, input().split()))
gcd = lambda x, y: gcd(y, x % y) if x % y else y


def factorization(n):
    arr, temp = [], n
    for i in range(2, int(-(-(n**0.5) // 1)) + 1):
        if temp % i == 0:
            cnt = 0
            while temp % i == 0:
                cnt = cnt + 1
                temp = temp // i
            arr.append([i, cnt])
    if temp != 1:
        arr.append([temp, 1])
    if arr == []:
        arr.append([n, 1])
    return arr


def make_divisors(n):
    divisors = list()
    for i in range(1, int(n**0.5) + 1):
        if n % i == 0:
            divisors.append(i)
            if i != n // i:
                divisors.append(n // i)
    divisors.sort()
    return divisors


class UnionFind:
    def __init__(self, n):
        self.n = n
        self.parents = [-1] * n

    def find(self, x):
        if not self.parents[x] < 0:
            self.parents[x] = self.find(self.parents[x])
            return self.parents[x]
        else:
            return x

    def union(self, x, y):
        x = self.find(x)
        y = self.find(y)

        if y == x:
            return None

        if self.parents[y] < self.parents[x]:
            x, y = y, x

        self.parents[x] += self.parents[y]
        self.parents[y] = x

    def size(self, x):
        return -self.parents[self.find(x)]

    def same(self, x, y):
        return self.find(x) == self.find(y)

    def members(self, x):
        root = self.find(x)
        return [i for i in range(0, self.n) if self.find(i) == root]

    def roots(self):
        return [i for i, x in enumerate(self.parents, 0) if x < 0]

    def group_count(self):
        return len(self.roots())

    def all_group_members(self):
        return {r: self.members(r) for r in self.roots()}

    def __str__(self):
        return "\n".join("{}: {}".format(r, self.members(r)) for r in self.roots())


mod = 10**9 + 7

# maincode-------------------------------------------------

n = ini()
a, A = inl(), 10**6 + 5
b, ans = [0] * A, 0

for i in a:
    if b[i] != 0:
        b[i] = 2
        continue
    for i in range(i, A, i):
        b[i] += 1

for i in a:
    if b[i] == 1:
        ans = ans + 1

print(ans)
