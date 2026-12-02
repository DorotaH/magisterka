n=int(input())
al = list(map(int, input().split()))
ratel = [0,0,0,0,0,0,0,0,0]

def check(a):
    if  1 <= a <= 399:
        return  0
    if  400 <= a <= 799:
        return 1
    if  800 <= a <= 1199:
        return 2
    if  1200 <= a <= 1599:
        return 3
    if  1600 <= a <= 1999:
        return 4
    if  2000 <= a <= 2399:
        return 5
    if  2400 <= a <= 2799:
        return 6
    if  2800 <= a <= 3199:
        return 7
    return 8

for a in al:
    i = check(a)
    ratel[i] += 1


zeroc = ratec = 0
for i in range(8):
    if ratel[i] == 0:
        zeroc += 1
    else:
        ratec += 1

if  ratel[8] == 0:
    print(ratec,ratec)
elif  1 <= ratel[8] <= 8:
    if ratec == 0:
        print(1,ratel[8])
    elif zeroc > ratel[8] or ratel[8] >= zeroc:
        print(ratec, ratec+ratel[8])
elif not ratec == 0:
    print(ratec,ratec+ratel[8])
else:
    print(1,ratel[8])
