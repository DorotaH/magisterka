t = int(input())
while t > 0:
    ans = 0
    n, m = [int(x) for x in input().split()]
    a, nn = [], n
    while nn > 0:
        a.append(input())
        nn = nn - 1
    for i in range(0, n):
        for j in range(0, n):
            if a[i][j] == "X":
                c, d = i, j
                r = 0
                p = 0
                q = 0
                while c < n and ((a[c][d] == "X" or a[c][d] == ".") and q < 2):
                    if a[c][d] != "X":
                        if p == 0:
                            p = r

                        q = q + 1
                    r = r + 1
                    c = c + 1
                if r >= m:
                    ans = 1

                c, d = i, j
                r1 = 0
                p1 = 0
                q = 0
                while c >= 0 and ((a[c][d] == "X" or a[c][d] == ".") and q < 2):
                    if a[c][d] != "X":
                        if p1 == 0:
                            p1 = r1

                        q = q + 1
                    r1 = r1 + 1
                    c = c - 1
                if r1 >= m:
                    ans = 1

                c, d = i, j
                r = 0
                p = 0
                q = 2
                while d < n and ((a[c][d] == "X" or a[c][d] == ".") and q < 2):
                    if a[c][d] != "X":
                        if p == 0:
                            p = r
                        q = q + 1

                    r = r + 1
                    d = d + 1
                if r >= m:
                    ans = 1

                c, d = i, j
                r1 = 0
                p1 = 0
                q = 0
                while d >= 0 and ((a[c][d] == "X" or a[c][d] == ".") and q < 2):
                    if a[c][d] != "X":
                        if p1 == 0:
                            p1 = r1
                        q = q + 1
                    r1 = r1 + 1
                    d = d - 1
                if r1 >= m:
                    ans = 1

                c, d = i, j
                r = 0
                p = 0
                q = 0
                while (
                    d < n and c < n and ((a[c][d] == "X" or a[c][d] == ".") and q < 2)
                ):
                    if a[c][d] != "X":
                        if p == 0:
                            p = r
                        q = q + 1
                    r = r + 1
                    d = d + 1
                    c = c + 1
                if r >= m:
                    ans = 1

                c, d = i, j
                r1 = 0
                p1 = 0
                q = 0
                while (
                    d >= 0 and c >= 0 and ((a[c][d] == "X" or a[c][d] == ".") and q < 2)
                ):
                    if a[c][d] != "X":
                        if p1 == 0:
                            p1 = r1
                        q = q + 1
                    r1 = r1 + 1
                    d = d - 1
                    c = c - 1
                if r1 >= m:
                    ans = 1

                # if i==0 and j==0:
                #    print(str(r1)+" "+str(p1)+" "+str(r)+" "+str(p))

                c, d = i, j
                r = 0
                p = 0
                q = 0
                while (
                    d < n and c >= 0 and ((a[c][d] == "X" or a[c][d] == ".") and q < 2)
                ):
                    if a[c][d] != "X":
                        if p == 0:
                            p = r
                        q = q + 1
                    r = r + 1
                    d = d + 1
                    c = c - 1
                if r >= m:
                    ans = 1

                c, d = i, j
                r1 = 0
                p1 = 0
                q = 0
                while (
                    d >= 0 and c < n and ((a[c][d] == "X" or a[c][d] == ".") and q < 2)
                ):
                    if a[c][d] != "X":
                        if p1 == 0:
                            p1 = r1
                        q = q + 1
                    r1 = r1 + 1
                    d = d - 1
                    c = c + 1
                if r1 >= m:
                    ans = 1

    if 1 == m:
        ans = 1
    if ans == 1:
        print("YES")
    else:
        print("NO")
    t -= 1
