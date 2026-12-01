n = int(input())
l = [*map(int, input().split())]


def cost(x):
    x -= 1
    return sum(l[i] * (abs(x - i) + abs(i - 0) + abs(0 - x)) for i in range(n))


res = float('inf')
for x in range(1, 1 + n):
    res = min(res, cost(x))
print(2 * res)
