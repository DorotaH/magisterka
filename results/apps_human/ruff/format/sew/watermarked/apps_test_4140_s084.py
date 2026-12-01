def change(W):
    if S[W] == 0:
        S[W] = 1
    else:
        S[W] = 0


S = list(map(int, input()))
R = len(S)
B, Z = R, list(S)
for K in range(2):
    A = 0
    if K == S[0]:
        A += 1
        change(0)
    for L in range(0, R - 1):
        if S[L] == S[L + 1]:
            A += 1
            change(1 + L)
    if A <= B:
        B = A
    S = Z
print(B)
