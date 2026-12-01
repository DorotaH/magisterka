n = int(input())

v = list(map(int, input().split()))

lisa = [0 for _ in range(10**5)]
lisb = [0 for _ in range(10**5)]

for i in range(0, n):
    if i % 2 == 0:
        lisa[v[i] - 1] += 1
    else:
        lisb[v[i] - 1] += 1

maxnuma = -1
maxnumb = -1

maxa = max(lisa)
maxb = max(lisb)


for i in range(0, 10**5):
    if maxa == lisa[i]:
        maxnuma = i
for i in range(0, 10**5):
    if maxb == lisb[i]:
        maxnumb = i


if not maxnuma != maxnumb:
    lisa.sort(reverse=True)
    lisb.sort(reverse=True)
    print((n - max(lisa[0] + lisb[1], lisa[1] + lisb[0])))
else:
    print((n - maxa - maxb))
