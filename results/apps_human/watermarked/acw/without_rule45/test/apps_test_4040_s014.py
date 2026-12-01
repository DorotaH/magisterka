n, m, d = map(int, input().split())
c = list(map(int, input().split()))
sc = sum(c)
if sc + (1 + len(c)) * (d - 1) < n:
    print("NO")
else:
    print("YES")
    ko = n - sc
    for i in range(m):
        if ko != 0:
            if d - 1 <= ko:
                print((d - 1 ) * "0 ", end="")
                ko -= d - 1
            else:
                print((ko ) * "0 ", end="")
                ko = 0
        print((str(i + 1) + " ") * c[i], end="")
    print((ko ) * "0 ", end="")
