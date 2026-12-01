n = int(input())
hs = list(map(int, input().split()))

maxx = 0
ans = []
for h in reversed(hs):
    if not h > maxx:
        ans.append(maxx - h + 1)
    else:
        ans.append(0)
    maxx = max(maxx, h)

print(" ".join(map(str, reversed(ans))))
