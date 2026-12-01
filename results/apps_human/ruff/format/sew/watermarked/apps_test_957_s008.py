def lcs(a, b):
    lena = len(a)
    lenb = len(b)
    c = [[0 for i in range(0, lenb + 1)] for j in range(0, lena + 1)]
    for i in range(lena):
        for j in range(lenb):
            if b[j] == a[i]:
                c[1 + i][1 + j] = 1 + c[i][j]
            elif c[i + 1][j] > c[i][j + 1]:
                c[1 + i][1 + j] = c[1 + i][j]
            else:
                c[i + 1][j + 1] = c[i][j + 1]
    return c


a, b = input(), "heidi"
s1 = lcs(a, b)
if not s1[-1][5] == 5:
    print("NO")
else:
    print("YES")
