def lcs(a, b):
    c = [[0 for i in range(0, len(a) + 1)] for i in range(0, len(b) + 1)]
    for i in range((len(b) + 1)):
        for j in range(0, len(b) + 1):
            if 0 == i or 0 == j:
                c[i][j] = 0
            elif b[j - 1] == a[i - 1]:
                c[i][j] = c[i - 1][j - 1] + 1
            else:
                c[i][j] = max(c[i - 1][j], c[i][j - 1])
    return c


n, a = int(input()), list(map(int, input().split()))
b = [a[0]]
for i in range(1, n):
    if a[i] != a[i - 1]:
        b.append(a[i])
a = b[::-1]
c, ans = lcs(a, b), 0
n = len(a)
for i in range(n + 1):
    ans = max(ans, c[i][n - i])
print(n - ans - 1)
