import sys

input = sys.stdin.readline
sys.setrecursionlimit(10**6)
from bisect import bisect_left, bisect_right

N, M = map(int, input().split())
AB, LR = (
    [[0, 0]] + [[int(i) for i in input().split()] for _ in range(N)] + [[1 << 40, 0]],
    [[int(i) for i in input().split()] for _ in range(M)],
)

N = N + 2

# 座圧
compressed, bomb = sorted([a for a, b in AB]), [0] * N
for a, b in AB:
    a = bisect_left(compressed, a)
    bomb[a] = b
diff = [bomb[i - 1] ^ bomb[i] for i in range(1, N)]

# 辺を貼る
vec, convert = [[] for _ in range(N)], {}
for i, (l, r) in enumerate(LR):
    if compressed[-1] < l or r < compressed[0]:
        continue
    l = bisect_left(compressed, l) - 1
    r = bisect_right(compressed, r) - 1
    if r <= l:
        continue
    vec[l].append(r)
    vec[r].append(l)
    convert[(l, r)] = i

# 全域木の構築
visited, parent = [False] * N, [-1] * N
ret = list()


def dfs(pre, cur):
    for nex in vec[cur]:
        if nex == pre or visited[nex]:
            continue
        visited[nex] = True
        dfs(cur, nex)
    if pre == -1 and diff[cur] == 1:
        return False
    if diff[cur] == 1:
        diff[cur] ^= 1
        diff[pre] ^= 1
        ret.append(1 + convert[(min(pre, cur), max(pre, cur))])
    return True


for i in range(N - 1):
    if visited[i]:
        continue
    visited[i] = True
    if not dfs(-1, i):
        print(-1)
        break
else:
    ret.sort()
    print(len(ret))
    print(*ret)
