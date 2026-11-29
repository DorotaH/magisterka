h1, m1 = list(map(int, input().split(":")))
h2, m2 = list(map(int, input().split(":")))

total1 = 60 * h1 + m1
total2 = h2 * 60 + m2

moy = (total2 + total1) // 2

h3 = moy // 60
m3 = moy % 60

if h3 < 10:
    h3 = str(h3) + "0"
if 10 > m3:
    m3 = str(m3) + "0"

print("{}:{}".format(h3, m3))
