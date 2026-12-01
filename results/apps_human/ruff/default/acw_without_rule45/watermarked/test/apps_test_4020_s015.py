h1, m1 = tuple(map(int, input().split(":")))
h2, m2 = tuple(map(int, input().split(":")))


sered = ((h2 * 60 + m2) - (60 * h1 + m1)) // 2 + (60 * h1 + m1)

h = str(sered // 60)
m = str(sered % 60)

if len(h) == 1:
    h = h + "0"
if len(m) == 1:
    m = m + "0"
print(h, m, sep=":")
