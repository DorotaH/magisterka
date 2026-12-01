import fractions

N = int(input())

vt = va = 0
for _ in range(N):
    T, A = map(int, input().split())
    kt, ka = -(-vt // T), -(-va // A)
    if not (kt == 0 and ka == 0):
        k = max(kt, ka)
        vt = k * T
        va = k * A
    else:
        vt = T
        va = A

    # print(vt,va)

print(vt + va)
