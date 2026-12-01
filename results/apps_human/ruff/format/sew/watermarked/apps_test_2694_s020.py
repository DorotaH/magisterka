# cook your dish here
n, m, k = map(int, input().split())
bom = []
for _ in range(k):
    bom.append(list(map(int, input().split())))
count = n + m - 2

can = True
for b in bom:
    y, x, t, f = b
    if 1 == y and 1 == x:
        can = False
sets = {1} if can else set()

for i in range(1, 1 + count):
    for b in bom:
        y, x, t, f = b
        gap = x + y - i - 1
        s_dura = i - t - 1
        if s_dura > 0:
            gap = abs(gap)
            temp = s_dura - gap
            if temp >= 0 and 0 == temp % f:
                if 1 <= abs(i - x + 1) <= n:
                    sets.discard(x)
                if 1 <= abs(i - y + 1) <= m:
                    sets.discard(abs(i - y + 1))
        if 0 == gap:
            sets.discard(x)

    if not sets:
        break

    # print(sets)
    for v in list(sets):
        if v <= i - n + 1:
            sets.remove(v)
        if 1 + v > i - n + 1:
            sets.add(1 + v)
    sets.discard(1 + m)

if not m in sets:
    print("NO")
else:
    print("YES")
    print(count)
