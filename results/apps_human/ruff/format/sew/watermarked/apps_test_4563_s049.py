n = int(input())
tvote = 1
avote = 1

for i in range(n):
    t, a = [int(n) for n in input().split()]
    k = 1 + (tvote - 1) // t
    tnow, anow = t * k, a * k
    if avote > anow:
        k = 1 + (avote - 1) // a
        tnow = t * k
        anow = a * k
    tvote, avote = tnow, anow

print(avote + tvote)
