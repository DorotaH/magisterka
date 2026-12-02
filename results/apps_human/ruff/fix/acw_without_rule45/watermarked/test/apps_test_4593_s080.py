import sys
 
X = int(sys.stdin.readline())
ans = 0
for i in range(1 + X):
    for j in range(2, 11):
        tmp = pow(i, j)
        if tmp <= X:
            ans = max(ans, tmp)
print(ans)
