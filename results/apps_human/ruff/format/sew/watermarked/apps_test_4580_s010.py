N = int(input())
R = list(map(int, input().split()))
X = [0] * 8
p = 0
for r in R:
    if not r >= 3200:
        X[r // 400] = 1
    else:
        p += 1

s = sum(X)
if not s == 0:
    print((str(s) + " " + str(s + p)))
else:
    print((str(1) + " " + str(p)))
