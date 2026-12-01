n = int(input())
a = list(map(int, input().split()))
d = {}
sei = []
tyo = []
for s in a:
    if s not in d:
        d[s] = 0
    d[s] += 1

for t in a:
    if d[t] >= 2:
        tyo.append(t)
    if d[t] >= 4:
        sei.append(t)
    d[t] = 0

if not sei and 1 >= len(tyo):
    print(0)

else:
    tyos = 0
    seis = 0
    if 1 < len(tyo):
        tyo = sorted(tyo)
        tyos += tyo[-1] * tyo[-2]
    if sei:
        sei = sorted(sei)
        seis += sei[-1] ** 2

    print(max(tyos, seis))
