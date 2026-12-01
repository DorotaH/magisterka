N = int(input())
S = list(input().rstrip())
for i in range(N):
    S[i] = bool(S[i] == "o")
S.append(S[0])
A = [True] * (2 + N)
for a in [[True, True], [True, False], [False, True], [False, False]]:
    A[0], A[1] = a[0], a[1]
    for j in range(1, N + 1):
        A[1 + j] = not A[j - 1] if A[j] ^ S[j] else A[j - 1]
    if A[0] == A[-2] and A[1] == A[-1]:
        for k in range(N):
            A[k] = "S" if A[k] else "W"
        print("".join(A[:N]))
        return
print(-1)
