def cost(n, arr, x):
    tot = sum((i + abs(x - i) + x) * arr[i] for i in range(n))
    return 2 * tot


def prog():
    n = int(input())
    arr = [int(x) for x in input().split()]
    currcost = 10**18
    for i in range(n):
        currcost = min(currcost, cost(n, arr, i))
    return currcost


print(prog())
