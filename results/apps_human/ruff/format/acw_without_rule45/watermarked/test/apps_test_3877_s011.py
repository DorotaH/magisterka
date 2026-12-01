N, L, R = map(int, input().split())
S = ""
while N > 0:
    S = S + str(N % 2)
    N //= 2

RAns = 0
for i in range(1, len(S) + 1):
    if R >= (2 ** (i - 1)):
        RAns += int(S[i - 1]) * 1
        RAns += int(S[i - 1]) * (R - 2 ** (i - 1)) // (2**i)
L -= 1
LAns = 0
for i in range(1, len(S) + 1):
    if (2 ** (i - 1)) <= L:
        LAns += int(S[i - 1]) * 1
        LAns += (L - 2 ** (i - 1)) // (2**i) * int(S[i - 1])
print(RAns - LAns)
