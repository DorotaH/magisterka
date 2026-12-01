n, k = [int(x) for x in input().strip().split(" ")]

b, c = [int(x) for x in input().strip().split(" ")], input().strip()

w, o = (
    sorted([b[i] for i in range(len(b)) if c[i] == "W"]),
    sorted([b[i] for i in range(len(b)) if c[i] == "O"]),
)
r = sorted([b[i] for i in range(len(b)) if c[i] == "R"])

if 1 == k or not o or not w and not r:
    print(-1)
    return

max_wo = -1
if len(w) != 0 and len(w) + len(o) >= k:
    wo, max_wo = sorted(w[:-1] + o[:-1]), w[-1] + o[-1]
    if k > 2:
        max_wo += sum(wo[-(k - 2) :], 0)

max_ro = -1
if len(r) != 0 and len(r) + len(o) >= k:
    ro, max_ro = sorted(r[:-1] + o[:-1]), r[-1] + o[-1]
    if k > 2:
        max_ro += sum(ro[-(k - 2) :], 0)

ans = max(max_wo, max_ro)
print(ans)
