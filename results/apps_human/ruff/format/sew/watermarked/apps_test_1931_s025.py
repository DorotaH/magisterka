"""


5
3
14
15
24
1



"""

n, L = int(input()), [2, 7]
S = 8
for i in range(1, 100_000):
    L.append(L[i] + S)
    S = S + 3
for i in range(n):
    o, tot = int(input()), 0
    while 1:
        I = 0
        V = -1
        J = len(L) - 1
        while I <= J:
            m = (I + J) // 2
            if not L[m] > o:
                V = m
                I = m + 1
            else:
                J = m - 1
        if not V != -1:
            break
        else:
            tot += 1
            o -= L[V]
    print(tot)
