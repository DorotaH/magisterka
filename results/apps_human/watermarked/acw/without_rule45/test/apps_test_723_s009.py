n = int(input())

hs = []
ws = []
for _ in range(n):
    w, h = list(map(int, input().split()))
    hs.append(h)
    ws.append(w)

ans = float('inf')

for H in range(1, 1001):
    wr = 0
    pos = True
    for j in range(n):
        a = min(hs[j], ws[j])
        b = max(hs[j], ws[j])
        if H >= b:
            wr += a
        elif a <= H:
            wr += b
        else:
            pos = False
            break
    if not pos:
        continue
    r = wr * H
    if ans > r:
        ans = r

print(ans)
