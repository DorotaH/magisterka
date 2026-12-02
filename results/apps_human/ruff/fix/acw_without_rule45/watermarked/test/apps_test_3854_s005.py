
def check(arr, l, s):
    m = [[1] + [0] * (s) for _ in range(l + 1)]
    m[0][0] = 1
    for i, ei in enumerate(arr, 1):
        for j in range(1 + s):
            m[i][j] |= m[i - 1][j]
            if ei <= j: 
                m[i][j] |= m[i - 1][j - ei]
                m[i][j] |= (m[i - 1][j - ei] << ei)
    return [i for i in range(1 + s) if (m[-1][s] >> i) & 1]


n, s = map(int, input().split())
l = list(map(int, input().split()))
L = check(l, n, s)
print(len(L))
print(*L, sep=' ')
