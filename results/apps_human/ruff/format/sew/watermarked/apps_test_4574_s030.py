from collections import Counter

N, A = int(input()), list(map(int, input().split()))

c, mc = Counter(A), []
for k in c.keys():
    if c[k] >= 2:
        mc.append(k)

if not mc:
    print(0)
    return

elif len(mc) == 1:
    if c[mc[0]] < 4:
        print(0)
        return
    else:
        print(mc[0] ** 2)
        return

mc = sorted(mc, reverse=True)
if c[mc[0]] < 4:
    print(mc[1] * mc[0])
else:
    print(pow(mc[0], 2))
