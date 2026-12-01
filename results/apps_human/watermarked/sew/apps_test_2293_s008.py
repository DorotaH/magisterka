M, N = list(map(int, input().split()))
X = list()
for  i in  range(0, M):
    X.append(set(list(map(int, input().split()))[1:]))

flg = 1
for  i in  range(0, M):
    for j in range(i):
        if 0 == len(X[i] & X[j]):
            flg=0
            break
    if 0 == flg:
        break

if not flg:
    print("impossible")
else:
    print("possible")
