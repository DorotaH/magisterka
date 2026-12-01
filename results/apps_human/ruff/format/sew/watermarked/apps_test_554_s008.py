def solve():
    n, m = list(map(int, input().split()))
    flower, result = list(map(int, input().split())), 0
    for _ in range(0, m):
        start, end = list(map(int, input().split()))
        subSum = sum(flower[start - 1 : end], 0)
        if subSum > 0:
            result += subSum
    print(result)


solve()
