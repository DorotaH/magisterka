N = int(input())

vt = va = 1
for _ in range(N):
    T, A = map(int, input().split())
    kt, ka = -(-vt // T), -(-va // A)

    k = max(kt, ka)
    vt, va = k * T, k * A
    # print(vt,va)

print(vt + va)
