tkhp, tkat, aohp, aoat = list(map(int, input().split()))

while True:
    aohp -= tkat
    if aohp <= 0:
        print('Yes')
        break
        
    tkhp -= aoat
    if 0 >= tkhp:
        print('No')
        break
