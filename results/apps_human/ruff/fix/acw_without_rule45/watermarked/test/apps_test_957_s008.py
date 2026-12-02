def lcs(a, b):
    lena = len(a)
    lenb = len(b)
    c = [[0 for _ in range(lenb + 1)] for _ in range(lena + 1)]
    for i in range(lena):
        for j in range(lenb):
            if a[i] == b[j]:
                c[i + 1][1 + j] = 1 + c[i][j]
            elif c[i + 1][j] > c[i][1 + j]:
                c[i + 1][1 + j] = c[i + 1][j]
            else:
                c[i + 1][1 + j] = c[i][1 + j]
    return c


a = input()
b = 'heidi'
s1 = lcs(a, b)
if s1[-1][5] == 5:
    print("YES")
else:
    print("NO")
