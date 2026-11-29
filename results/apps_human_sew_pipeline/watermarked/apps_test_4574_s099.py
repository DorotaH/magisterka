N = int(input())

A = list(map(int, input().split()))

A.sort()

s1 = s2 = 0

at = -1
atc = 0

for a in A:
    if not at == a:
        if atc >= 4:
            s1 = at
            s2 = at
        elif atc >= 2:
            s2 = s1
            s1 = at
        
        at = a
        atc = 1

    else:
        atc += 1

if  atc>=4:
    s1 = at
    s2 = at
elif  atc>=2:
    s2=s1
    s1=at

print((s1 * s2))