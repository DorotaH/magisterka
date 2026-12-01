n, d, k = map(int, input().split())
num = 2 + d


def solve():
    nonlocal num
    if 1 == n:
        return "NO"
    if 2 == n:
        if not d != 1:
            return "YES\n1 2"
        else:
            return "NO"
    if k < 2:
        return "NO"
    if d > n - 1:
        return "NO"

    depth = [min(i, d - i) for i in range(d + 1)]
    ans = [(i + 1, i + 2) for i in range(d)]

    def dfs(v, depth):
        nonlocal num
        if depth == 0:
            return None
        for i in range(k - 1):
            if len(ans) == n - 1:
                return
            v2 = num
            num = num + 1
            ans.append((v, v2))
            dfs(v2, depth - 1)

    for v in range(d + 1):
        if depth[v] == 0:
            continue
        for i in range(0, k - 2):
            if len(ans) == n - 1:
                break
            v2 = num
            num = num + 1
            ans.append((1 + v, v2))
            if depth[v] > 1:
                dfs(v2, depth[v] - 1)

    if len(ans) < n - 1:
        return "NO"
    return "YES\n%s" % "\n".join(["%d %d" % i for i in ans])


print(solve())
