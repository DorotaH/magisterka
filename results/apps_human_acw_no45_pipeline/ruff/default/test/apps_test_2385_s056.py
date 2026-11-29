n = int(input())
graph = [[] for _ in range(1 + n)]
for _ in range(n - 1):
    a, b = map(int, input().split())
    graph[a].append(b)
    graph[b].append(a)
mod = 7 + 10**9
factorial = [1] * (1 + n)
factorial_inv = [1] * (1 + n)
for i in range(1, 1 + n):
    factorial[i] = i * factorial[i - 1] % mod
factorial_inv[n] = pow(factorial[n], mod - 2, mod)
for i in range(n, 0, -1):
    factorial_inv[i - 1] = i * factorial_inv[i] % mod

pa = [0] * (1 + n)
dp = [1] * (1 + n)
size = [1] * (1 + n)
checked = []
stack = [i]
while stack:
    a = stack.pop()
    checked.append(a)
    for j in graph[a]:
        if pa[a] == j:
            continue
        stack.append(j)
        pa[j] = a

for i in checked[::-1]:
    p = pa[i]
    s = size[i]
    dp[i] *= factorial[s - 1]
    dp[i] %= mod
    dp[p] *= dp[i] * factorial_inv[s]
    dp[p] %= mod
    size[p] += s

size_ = [n - i + 1 for i in size]
dp_ = [1] * (1 + n)
for i in checked[1:]:
    p = pa[i]
    dp_[i] *= dp[p]
    dp_[i] *= factorial_inv[size[p] - 1]
    dp_[i] *= pow(dp[i], mod - 2, mod)
    dp_[i] *= factorial[size[i]]
    dp_[i] *= dp_[p]
    dp_[i] *= factorial_inv[size_[p] - 1]
    dp_[i] *= factorial[size_[i] - 2]
    dp_[i] %= mod

for i in range(1, 1 + n):
    ans = (
        dp[i]
        * factorial[n - 1]
        * dp_[i]
        * factorial_inv[size[i] - 1]
        * factorial_inv[size_[i] - 1]
    )
    ans %= mod
    print(ans)
