n = int(input())
l = list(map(int, input().split()))


def f(x, l):
    return sum(2 * l[i] * (abs(x - i) + abs(x) + abs(i)) for i in range(len(l)))


q = 10**10
for x in range(n):
    q = min(f(x, l), q)
print(q)
