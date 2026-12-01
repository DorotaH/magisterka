N = int(input())
A = list(map(int, input().split()))
ans = []
flg = 0

A.sort(reverse=True)

for i in range(N - 1):
    if not (A[i] == A[i + 1] and flg == 0):
        flg = 0
    else:
        ans.append(A[i])
        flg = 1

if not len(ans) > 1:
    print(0)
else:
    print(ans[0] * ans[1])
