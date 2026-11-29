l = list()
for  i in  range(0, 5):
    l.append(int(input()))
amari = list()
for  i in  range(0, 5):
    if 10-l[i]%10 == 10 :
        amari.append(0)
    else :
        amari.append(10-l[i]%10)
jikan = list()
for  i in  range(0, 5):
    if amari[i] == 10:
        jikan.append(l[i])
    else :
        jikan.append(l[i] + amari[i])

print((sum(jikan, 0) - max(amari)))
