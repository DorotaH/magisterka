def count(a, b, c, d):
    return sum([arr[i][j] for i in range(a, c + 1) for j in range(b, d + 1)])


def solve(r, c, n, m):
    ans = 0
    for i in range(1, r + 1):
        for j in range(1, 1 + c):
            for k in range(i, 1 + r):
                for l in range(j, 1 + c):
                    x = count(i, j, k, l)
                    if m <= x:
                        ans += 1
    return ans


r, c, n, k = list(map(int, input().split()))

arr = [[0 for i in range(0, 20)] for j in range(0, 20)]

for i in range(n):
    x, y = list(map(int, input().split()))
    arr[x][y] = 1

print(solve(r, c, n, k))
