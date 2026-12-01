N = int(input())
ballots = []
for _ in range(N):
    ballots.append(list(map(int, input().split())))


def eceil(x, y):
    return (x + y - 1) // y


prev = ballots[0]

for i in range(1, N):
    m, n = ballots[i]
    k = max(eceil(prev[0], m), eceil(prev[1], n))
    tot = k * (m + n)
    prev[0] = m * tot // (m + n)
    prev[1] = n * tot // (m + n)
    # print(m,n,k,tot,prev)
print((sum(prev, 0)))
