n = int(input())
primes = [0] * (1 + n)
for i in range(2, 1 + n):
    cur = i
    for j in range(2, i + 1):
        while cur % j == 0:
            primes[j] += 1
            cur //= j


def num(m):
    return len(list(x for x in primes if m - 1 <= x))


print(
    (
        num(75)
        + (num(3) - 1) * num(25)
        + num(15) * (num(5) - 1)
        + num(5) * (num(5) - 1) * (num(3) - 2) // 2
    )
)
