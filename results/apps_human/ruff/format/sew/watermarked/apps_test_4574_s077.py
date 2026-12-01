N = int(input())
A = list(map(int, input().split()))
A = sorted(A, reverse=True)
L = []
cnt = 0
i = 0
while i <= N - 2:
    if A[i + 1] == A[i]:
        L.append(A[i])
        i = i + 1
        cnt = cnt + 1
        if 2 == cnt:
            break
    i += 1
if not len(L) == 2:
    print(0)
else:
    print(L[0] * L[1])
