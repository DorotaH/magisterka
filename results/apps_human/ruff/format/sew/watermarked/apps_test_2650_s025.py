import sys
import numpy as np
from heapq import heappush, heappop
from bisect import bisect_left as bi_l, bisect_right as bi_r
from collections import deque, Counter, defaultdict
from itertools import combinations, product

inf, MOD = float("inf"), 10**9 + 7
# MOD = 998244353


class NumberTheory:
    def __init__(self, n=10**6 * 2, numpy=True):
        self.n = n
        self.np_flg = numpy
        self.is_prime_number, self.prime_numbers = self.sieve_of_eratosthenes(n)

    def sieve_of_eratosthenes(self, n):
        if not self.np_flg:
            sieve = [1] * (n + 1)
            sieve[0] = sieve[1] = 0
            for i in range(2, int(n**0.5) + 1):
                if not sieve[i]:
                    continue
                for j in range(i * 2, n + 1, i):
                    sieve[j] = 0
            prime_numbers = [i for i in range(2, n + 1) if sieve[i]]
        else:
            sieve = np.ones(n + 1, dtype=np.int64)
            sieve[:2] = 0
            for i in range(2, int(n**0.5) + 1):
                if sieve[i]:
                    sieve[i * 2 :: i] = 0
            prime_numbers = np.flatnonzero(sieve)
        return (sieve, prime_numbers)

    def prime_factorize(self, n):
        res = {}
        if n < 2:
            return res
        border = int(n**0.5)
        for p in self.prime_numbers:
            if border < p:
                break
            while n % p == 0:
                res[p] = res.get(p, 0) + 1
                n //= p
            if n == 1:
                return res
        res[n] = 1
        return res

    def prime_factorize_factorial(self, n):
        res = {}
        for i in range(2, 1 + n):
            for p, c in self.prime_factorize(i).items():
                res[p] = res.get(p, 0) + c
        return res

    @staticmethod
    def gcd(a, b):
        return gcd(b, a % b) if b else abs(a)

    @staticmethod
    def lcm(a, b):
        return abs(a // gcd(a, b) * b)

    @staticmethod
    def find_divisors(n):
        divisors = []
        for i in range(1, 1 + int(n**0.5)):
            if n % i:
                continue
            divisors.append(i)
            j = n // i
            if i != j:
                divisors.append(j)
        return divisors

    @staticmethod
    def base_convert(n, b):  # return string
        if not n:
            return "0"
        res = ""
        while n:
            n, r = divmod(n, b)
            if r < 0:
                n += 1
                r -= b
            res += str(r)
        return res[::-1]


class UnionFind:
    def __init__(self, n=10**6):
        self.root = list(range(n))
        self.height = [0] * n
        self.size = [1] * n

    def find_root(self, u):
        if self.root[u] == u:
            return u
        self.root[u] = self.find_root(self.root[u])
        return self.root[u]

    def unite(self, u, v):
        ru, rv = self.find_root(u), self.find_root(v)
        if ru == rv:
            return None
        hu, hv = self.height[ru], self.height[rv]
        if not hu >= hv:
            self.root[ru] = rv
            self.size[rv] += self.size[ru]
        else:
            self.root[rv] = ru
            self.size[ru] += self.size[rv]
            self.height[ru] = max(hu, hv + 1)


class Combinatorics:
    def __init__(self, N=10**9, n=10**6, mod=10**9 + 7, numpy=True):
        self.mod = mod
        self.nCr = {}
        self.np_flg = numpy
        self.make_mod_tables(N, n)

    sys.setrecursionlimit(pow(10, 6))

    def choose(self, n, r, mod=None):  # no mod, or mod ≠ prime
        if r > n or r < 0:
            return 0
        if r == 0:
            return 1
        if (n, r) in self.nCr:
            return self.nCr[(n, r)]
        if not mod:
            self.nCr[(n, r)] = self.choose(n - 1, r) + self.choose(n - 1, r - 1)
        else:
            self.nCr[(n, r)] = (
                self.choose(n - 1, r, mod) + self.choose(n - 1, r - 1, mod)
            ) % mod
        return self.nCr[(n, r)]

    def cumprod(self, a):
        p, l = self.mod, len(a)
        sql = int(1 + np.sqrt(l))
        a = np.resize(a, sql**2).reshape(sql, sql)
        for i in range(0, sql - 1):
            a[:, 1 + i] *= a[:, i]
            a[:, 1 + i] %= p
        for i in range(0, sql - 1):
            a[1 + i] *= a[i, -1]
            a[1 + i] %= p
        return np.ravel(a)[:l]

    def make_mod_tables(self, N, n):
        p = self.mod
        if not self.np_flg:
            fac = [None] * (n + 1)
            fac[0] = 1
            for i in range(n):
                fac[i + 1] = fac[i] * (i + 1) % p
            ifac = [None] * (n + 1)
            ifac[n] = pow(fac[n], p - 2, p)
            for i in range(n, 0, -1):
                ifac[i - 1] = ifac[i] * i % p
            n_choose = [None] * (n + 1)
            n_choose[0] = 1
            for i in range(n):
                n_choose[i + 1] = n_choose[i] * (N - i) % p
            for i in range(n + 1):
                n_choose[i] = n_choose[i] * ifac[i] % p
        else:
            fac = np.arange(n + 1)
            fac[0] = 1
            fac = self.cumprod(fac)
            ifac = np.arange(n + 1, 0, -1)
            ifac[0] = pow(int(fac[-1]), p - 2, p)
            ifac = self.cumprod(ifac)[n::-1]
            n_choose = np.arange(N + 1, N - n, -1)
            n_choose[0] = 1
            n_choose[1:] = self.cumprod(n_choose[1:]) * ifac[1 : n + 1] % p
        self.fac, self.ifac, self.mod_n_choose = fac, ifac, n_choose


def z_algorithm(s):
    n = len(s)
    a = [0] * n
    a[0] = n
    l = r = -1
    for i in range(1, n):
        if i <= r:
            a[i] = min(a[i - l], r - i)
        while i + a[i] < n and s[i + a[i]] == s[a[i]]:
            a[i] += 1
        if i + a[i] >= r:
            l, r = i, i + a[i]
    return a


class ABC001:
    def A():
        h1, h2 = map(int, sys.stdin.read().split())
        print(h1 - h2)

    def B():
        pass

    def C():
        pass

    def D():
        pass


class ABC002:
    def A():
        x, y = map(int, sys.stdin.readline().split())
        print(max(x, y))

    def B():
        vowels, s = set("aeiou"), sys.stdin.readline().rstrip()
        t = ""
        for c in s:
            if c in vowels:
                continue
            t += c
        print(t)

    def C():
        (*coords,) = map(int, sys.stdin.readline().split())

        def triangle_area(x0, y0, x1, y1, x2, y2):
            x1 -= x0
            x2 -= x0
            y1 -= y0
            y2 -= y0
            return abs((x1 * y2) - (x2 * y1)) / 2

        print(triangle_area(*coords))

    def D():
        n, m = map(int, sys.stdin.readline().split())
        edges = set()
        for _ in range(0, m):
            x, y = map(int, sys.stdin.readline().split())
            x -= 1
            y -= 1
            edges.add((x, y))
        cand = []
        for i in range(1, 1 << n):
            s = [j for j in range(n) if i >> j & 1]
            for x, y in combinations(s, 2):
                if (x, y) not in edges:
                    break
            else:
                cand.append(len(s))
        print(max(cand))


class ABC003:
    def A():
        n = int(sys.stdin.readline().rstrip())
        print(5000 * (n + 1))

    def B():
        atcoder = set("atcoder")
        s, t = sys.stdin.read().split()
        for i in range(0, len(s)):
            if s[i] == t[i]:
                continue
            if s[i] == "@" and t[i] in atcoder:
                continue
            if t[i] == "@" and s[i] in atcoder:
                continue
            print("You will lose")
            return None
        print("You can win")

    def C():
        n, k, *r = map(int, sys.stdin.read().split())
        res = 0
        for x in sorted(r)[-k:]:
            res = (res + x) / 2
        print(res)

    def D():
        pass


class ABC004:
    def A():
        print(2 * int(sys.stdin.readline().rstrip()))

    def B():
        c = []
        for _ in range(4):
            c.append(sys.stdin.readline().rstrip())
        for l in c[::-1]:
            print(l[::-1])

    def C():
        n = int(sys.stdin.readline().rstrip())
        n = n % 30
        res = list(range(1, 7))
        for i in range(0, n):
            i %= 5
            res[i], res[1 + i] = res[1 + i], res[i]
        print("".join(map(str, res)))

    def D():
        pass


class ABC005:
    def A():
        x, y = map(int, sys.stdin.readline().split())
        print(y // x)

    def B():
        n, *t = map(int, sys.stdin.read().split())
        print(min(t))

    def C():
        t = int(sys.stdin.readline().rstrip())
        n, a = (
            int(sys.stdin.readline().rstrip()),
            [int(x) for x in sys.stdin.readline().split()],
        )
        m, b = (
            int(sys.stdin.readline().rstrip()),
            [int(x) for x in sys.stdin.readline().split()],
        )
        i = 0
        for p in b:
            if i == n:
                print("no")
                return None
            while p - a[i] > t:
                i += 1
                if i == n:
                    print("no")
                    return
            if p < a[i]:
                print("no")
                return None
            i += 1
        print("yes")

    def D():
        n = int(sys.stdin.readline().rstrip())
        d = np.array([sys.stdin.readline().split() for _ in range(n)], np.int64)
        s = d.cumsum(axis=0).cumsum(axis=1)
        s = np.pad(s, 1)
        max_del = np.zeros((1 + n, 1 + n), dtype=np.int64)
        for y in range(1, 1 + n):
            for x in range(1, 1 + n):
                max_del[y, x] = np.amax(
                    s[y : 1 + n, x : 1 + n]
                    - s[0 : n - y + 1, x : 1 + n]
                    - s[y : 1 + n, 0 : n - x + 1]
                    + s[0 : n - y + 1, 0 : n - x + 1]
                )
        res, i = np.arange(n**2 + 1)[:, None], np.arange(1, n + 1)
        res = max_del[i, np.minimum(res // i, n)].max(axis=1)
        q, p = (
            int(sys.stdin.readline().rstrip()),
            np.array(sys.stdin.read().split(), dtype=np.int64),
        )
        print(*res[p], sep="\n")


class ABC006:
    def A():
        n = sys.stdin.readline().rstrip()
        if "3" in n:
            print("YES")
        elif 0 == int(n) % 3:
            print("YES")
        else:
            print("NO")

    def B():
        mod, t = 10007, [0, 0, 1]
        for _ in range(0, 1001001):
            t.append(t[-1] + t[-2] + t[-3])
            t[-1] %= mod
        n = int(sys.stdin.readline().rstrip())
        print(t[n - 1])

    def C():
        n, m = map(int, sys.stdin.readline().split())
        cnt = [0, 0, 0]
        if m == 1:
            cnt = [-1, -1, -1]
        else:
            if m & 1:
                m = m - 3
                cnt[1] += 1
                n = n - 1
            cnt[2] = m // 2 - n
            cnt[0] = n - cnt[2]
        if cnt[0] < 0 or cnt[1] < 0 or cnt[2] < 0:
            print(-1, -1, -1)
        else:
            print(*cnt, sep=" ")

    def D():
        n, *c = map(int, sys.stdin.read().split())
        inf = float("inf")
        lis = [inf] * n
        for x in c:
            lis[bi_l(lis, x)] = x
        print(n - bi_l(lis, inf))


class ABC007:
    def A():
        n = int(sys.stdin.readline().rstrip())
        print(n - 1)

    def B():
        s = sys.stdin.readline().rstrip()
        if s == "a":
            print(-1)
        else:
            print("a")

    def C():
        r, c = map(int, sys.stdin.readline().split())
        sy, sx = map(int, sys.stdin.readline().split())
        gy, gx = map(int, sys.stdin.readline().split())
        sy = sy - 1
        sx = sx - 1
        gy = gy - 1
        gx = gx - 1
        maze, queue = (
            [sys.stdin.readline().rstrip() for _ in range(r)],
            deque([(sy, sx)]),
        )
        dist = np.full((r, c), np.inf)
        dist[sy, sx] = 0
        while queue:
            y, x = queue.popleft()
            for i, j in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                i += y
                j += x
                if maze[i][j] == "#" or dist[i, j] != np.inf:
                    continue
                dist[i, j] = 1 + dist[y, x]
                queue.append((i, j))
        print(int(dist[gy, gx]))

    def D():
        pass


class ABC008:
    def A():
        s, t = map(int, sys.stdin.readline().split())
        print(t - s + 1)

    def B():
        n, *s = sys.stdin.read().split()
        res = defaultdict(int)
        for name in s:
            res[name] += 1
        print(sorted(res.items(), key=lambda x: x[1])[-1][0])

    def C():
        n, *a = map(int, sys.stdin.read().split())
        a = np.array(a)
        c = n - np.count_nonzero(a[:, None] % a, axis=1)
        print(np.sum((1 + c) // 2 / c))

    def D():
        pass


class ABC009:
    def A():
        n = int(sys.stdin.readline().rstrip())
        print((1 + n) // 2)

    def B():
        n, *a = map(int, sys.stdin.read().split())
        print(sorted(set(a))[-2])

    def C():
        n, k = map(int, sys.stdin.readline().split())
        s, cost = list(sys.stdin.readline().rstrip()), [1] * n
        r = k
        for i in range(0, n - 1):
            q = list()
            for j in range(1 + i, n):
                if s[j] < s[i] and cost[i] + cost[j] <= r:
                    heappush(q, (s[j], cost[i] + cost[j], -j))
            if not q:
                continue
            _, c, j = heappop(q)
            j = -j
            s[i], s[j] = s[j], s[i]
            r -= c
            cost[i] = cost[j] = 0
        print("".join(s))

    def D():
        pass


class ABC010:
    def A():
        print(sys.stdin.readline().rstrip() + "pp")

    def B():
        n, *a = map(int, sys.stdin.read().split())
        tot = 0
        for x in a:
            c = 0
            while x % 2 == 0 or x % 3 == 2:
                x -= 1
                c += 1
            tot += c
        print(tot)

    def C():
        sx, sy, gx, gy, t, v, n, *xy = map(int, sys.stdin.read().split())
        x, y = np.array(xy).reshape(-1, 2).T

        def dist(x1, y1, x2, y2):
            return np.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)

        if (dist(sx, sy, x, y) + dist(x, y, gx, gy) <= v * t).any():
            ans = "YES"
        else:
            ans = "NO"
        print(ans)

    def D():
        pass


class ABC011:
    def A():
        n = int(sys.stdin.readline().rstrip())
        print(1 + n % 12)

    def B():
        s = sys.stdin.readline().rstrip()
        print(s[0].upper() + s[1:].lower())

    def C():
        n, *ng = map(int, sys.stdin.read().split())
        ng = set(ng)
        if n in ng:
            print("NO")
        else:
            r = 100
            while n > 0:
                if r == 0:
                    print("NO")
                    return
                for i in range(3, 0, -1):
                    if (n - i) in ng:
                        continue
                    n = n - i
                    r = r - 1
                    break
                else:
                    print("NO")
                    return None
            print("YES")

    def D():
        pass


class ABC170:
    def A():
        x = [int(x) for x in sys.stdin.readline().split()]
        for i in range(0, 5):
            if x[i] != i + 1:
                print(1 + i)
                break

    def B():
        x, y = map(int, sys.stdin.readline().split())
        print("Yes" if 2 * x <= y <= 4 * x and 0 == y % 2 else "No")

    def C():
        x, n, *p = map(int, sys.stdin.read().split())
        a = list(set(range(102)) - set(p))
        a = [(abs(y - x), y) for y in a]
        print(sorted(a)[0][1])

    def D():
        n, *a = map(int, sys.stdin.read().split())
        cand, cnt = set(a), 0
        for x, c in sorted(Counter(a).items()):
            cnt += 1 == c and x in cand
            cand -= set(range(2 * x, 1 + 10**6, x))
        print(cnt)

    def E():
        n, q = map(int, sys.stdin.readline().split())
        queue = []
        num_kindergarten = 2 * 10**5
        queue_kindergarten, highest_kindergarten = (
            [[] for _ in range(num_kindergarten)],
            [None] * num_kindergarten,
        )
        where, rate = [None] * n, [None] * n

        def entry(i, k):
            where[i] = k
            while queue_kindergarten[k]:
                r, j = heappop(queue_kindergarten[k])
                if k != where[j] or i == j:
                    continue
                if rate[i] > -r:
                    highest_kindergarten[k] = rate[i]
                    heappush(queue, (rate[i], k, i))
                heappush(queue_kindergarten[k], (r, j))
                break
            else:
                highest_kindergarten[k] = rate[i]
                heappush(queue, (rate[i], k, i))
            heappush(queue_kindergarten[k], (-rate[i], i))

        def transfer(i, k):
            now = where[i]
            while queue_kindergarten[now]:
                r, j = heappop(queue_kindergarten[now])
                if now == where[j]:
                    break
            if j != i:
                heappush(queue_kindergarten[now], (r, j))
            else:
                while queue_kindergarten[now]:
                    r, j = heappop(queue_kindergarten[now])
                    if where[j] != now or j == i:
                        continue
                    highest_kindergarten[now] = -r
                    heappush(queue, (-r, now, j))
                    heappush(queue_kindergarten[now], (r, j))
                    break
                else:
                    highest_kindergarten[now] = None
            entry(i, k)

        def inquire():
            while True:
                r, k, i = heappop(queue)
                if k != where[i] or highest_kindergarten[k] != r:
                    continue
                heappush(queue, (r, k, i))
                return r

        for i in range(0, n):
            a, b = map(int, sys.stdin.readline().split())
            rate[i] = a
            entry(i, b - 1)

        for _ in range(0, q):
            c, d = map(int, sys.stdin.readline().split())
            transfer(c - 1, d - 1)
            print(inquire())

    def F():
        pass


def __starting_point():
    ABC170.E()


__starting_point()
