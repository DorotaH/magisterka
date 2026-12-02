def count(a, b, c, d):
    return sum(arr[i][j] for i in range(a, 1 + c) for j in range(b, 1 + d))


def solve(r, c, n, m):
    ans = 0
    for i in range(1, 1 + r):
        for j in range(1, 1 + c):
            for k in range(i, 1 + r):
                for l in range(j, 1 + c):
                    x = count(i, j, k, l)
                    if m <= x:
                        ans += 1
    return ans


r, c, n, k = list(map(int, input().split()))

arr = [[0 for _ in range(20)] for _ in range(20)]

for _ in range(n):
    x, y = list(map(int, input().split()))
    arr[x][y] = 1

print(solve(r, c, n, k))
