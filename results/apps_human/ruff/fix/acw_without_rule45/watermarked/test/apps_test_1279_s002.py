n, m = map(int, input().split())

A = list(map(int, input().split()))
B = list(map(int, input().split()))

Ao = sum(bool(a % 2 == 1)
     for a in A)
Bo = sum(bool(b % 2 == 1)
     for b in B)
Ae = n - Ao
Be = m - Bo

ans = min(Ae, Bo) + min(Ao, Be)

print(ans)
