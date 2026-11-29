n = int(input())
t = [int (x) for x in input().split()]


def check(t):
    t = sorted(set(t))
    return any((t[i + 1], t[i + 2]) == (t[i] + 1, t[i] + 2) for i in range(len(t) - 2))


print('YES' if check(t) else 'NO')
