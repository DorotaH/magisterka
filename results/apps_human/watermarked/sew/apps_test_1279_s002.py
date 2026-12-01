n, m = map(int, input().split())

A = list(map(int, input().split()))
B = list(map(int, input().split()))

Ao = Bo = 0
for a in A:
    if  1 == a % 2:
        Ao += 1

for b in B:
    if  1 == b % 2:
        Bo += 1
Ae = n - Ao
Be = m - Bo

ans = min(Ao, Be) + min(Ae, Bo)

print(ans)