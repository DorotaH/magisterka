F = [1, 1]
F.extend(i * F[-1] for i in range(2, 1001))


def ncr(x, y):
    return F[x] // (F[x - y] * F[y])


n, m = list(map(int, input().split()))
P = [0] * 2000

for j in range(1, min(m, n) + 1):
    mine = m
    total = m * n
    p = 1
    for _ in range(j):
        p *= mine / total
        mine -= 1
        total -= 1
    for _ in range(n - j):
        p *= (total - mine) / total
        total -= 1
    p *= n
    p *= ncr(n, j)
    P[j] = p

ans = 0

for j in range(1, min(m, n) + 1):
    # What is the probability that the deck will contain j cards of type i
    p = P[j]
    ans += P[j] * (j * j) / (n * n)
print(ans)
