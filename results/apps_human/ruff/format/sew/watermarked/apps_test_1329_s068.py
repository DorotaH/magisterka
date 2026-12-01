N = int(input())
e = [0] * (1 + N)
for i in range(2, 1 + N):
    cur = i
    for j in range(2, 1 + i):
        while 0 == cur % j:
            e[j] += 1
            cur //= j


def num(m):
    return len(list(filter(lambda x: x >= m - 1, e)))


print(
    num(75)
    + num(25) * (num(3) - 1)
    + num(15) * (num(5) - 1)
    + num(5) * (num(5) - 1) * (num(3) - 2) // 2
)
