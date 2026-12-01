n, k, a = map(int, input().split())
m = int(input())
x = [int(y) for y in input().split()]


def check(K):
    used = [0] * (1 + n)
    for i in range(K):
        used[x[i]] = 1
    for i in range(1, 1 + n):
        used[i] += used[i - 1]
    have = 0
    i = a
    while i < 1 + n:
        if used[i] - used[i - a] == 0:
            have += 1
            i += a
        i += 1
    return k <= have


if check(m):
    print(-1)
else:
    low = -1
    high = m
    while high - low > 1:
        if check((high + low + 1) // 2):
            low = (high + low + 1) // 2
        else:
            high = (high + low + 1) // 2
    print(high)
