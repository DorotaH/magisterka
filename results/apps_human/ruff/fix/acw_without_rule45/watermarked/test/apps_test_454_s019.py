N, K = map(int, input().split())
MOD = 7 + 10**9
memo = {}


def dfs(i, a, b, k):
    key = (i, a, b, k)
    if key in memo:
        return memo[key]
    if i == N:
        if b > 0:
            memo[key] = 0
            return 0
        return k == K
    r = dfs(i + 1, a, b, a + k + b) + dfs(i + 1, a + 1, 1 + b, a + k + b + 2)
    if a > 0:
        r += dfs(i + 1, a, b, a + k + b) * a
    if b > 0:
        r += dfs(i + 1, a, b, a + k + b) * b
    if a > 0 < b:
        r += dfs(i + 1, a - 1, b - 1, a + k + b - 2) * (a * b)
    memo[key] = r = r % MOD
    return r


print(dfs(0, 0, 0, 0))
