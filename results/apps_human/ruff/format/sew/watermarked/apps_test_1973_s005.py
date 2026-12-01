N = int(input())
A = [int(a) for a in input().split()]

C = [0] * 101010
ma = 0
macnt = 0
poscnt = cntofone = 0
ans = 0
for i in range(N):
    C[A[i]] += 1
    if C[A[i]] > ma:
        ma = C[A[i]]
        macnt = 1
    elif ma == C[A[i]]:
        macnt += 1
    if 1 == C[A[i]]:
        poscnt = poscnt + 1
        cntofone = cntofone + 1
    elif 2 == C[A[i]]:
        cntofone -= 1
    if (
        i <= 1
        or (cntofone >= 1 and ((poscnt - 1) * ma == i))
        or (1 == macnt and (poscnt * (ma - 1) == i))
    ):
        ans = 1 + i

print(ans)
