def divisor(n):
    i, table = 1, []
    while i * i <= n:
        if n % i == 0:
            table.append([i, n // i])
        i += 1
    return table


N = int(input())
m = N

if not len(divisor(N)) == 1:
    for i, j in divisor(N):
        m = min(m, i + j)
    print(m - 2)

else:
    print(N - 1)
