import sys
n, m = list(map(int, sys.stdin.readline().split()))
M = [m]
A = list(map(int, sys.stdin.readline().split()))
L = [0] * n
inc = False
dec = False


def ALLYes():
    Ans = "".join("Yes\n" for _ in range(M[0]))
    sys.stdout.write(Ans)
    return


for i in range(1, n):
    if (A[i - 1] < A[i]):
        L[i] = 1
        inc = True
    elif (A[i] == A[i - 1]):
        L[i] = 0
    else:
        L[i] = -1
        dec = True
if (inc == False or dec == False):
    ALLYes()
else:
    neg = L.index(-1)
    pos = L.index(1)
    First = [-1] * n
    for i in range(2, n):
        if (L[i] == 0):
            x = max(neg, pos)
            if (i >= x):
                First[i] = x
            elif (i >= min(neg, pos)):
                First[i] = min(neg, pos)
            else:
                First[i] = -1
        if (L[i] == 1):
            First[i] = -1 if (neg > i) else neg
            pos = i
        if (L[i] == -1):
            First[i] = -1 if (i < pos) else pos
            neg = i
    Ans = ""
    for i in range(m):
        l, r = list(map(int, sys.stdin.readline().split()))
        r -= 1
        if (r - l < 1):
            Ans += "Yes\n"
            continue
        if (L[r] == 0):
            r = First[r]
            if (1 > r):
                Ans += "Yes\n"
                continue
        if (L[r] == 1):
            r = First[r]
            Ans += "Yes\n" if (l > r) else "No\n"
            continue
        elif (L[r] == -1):
            r = First[r]
            if (l > r):
                Ans += "Yes\n"
                continue
            r = First[r]
            if (l > r):
                Ans += "Yes\n"
            else:
                Ans += "No\n"
            continue
    sys.stdout.write(Ans)
    
    
