n = int(input())
tvote = 1
avote = 1

for _ in range(n):
    t, a = [int(n) for n in input().split()]
    k = 1 + (tvote - 1) // t
    tnow = t * k
    anow = a * k
    if anow < avote:
        k = 1 + (avote - 1) // a
        tnow = t * k
        anow = a * k
    tvote = tnow
    avote = anow

print(avote + tvote)
