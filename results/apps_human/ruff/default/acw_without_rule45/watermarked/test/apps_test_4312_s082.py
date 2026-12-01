tkhp, tkat, aohp, aoat = map(int, input().split())

while True:
    aohp -= tkat
    if aohp <= 0:
        print("Yes")
        break

    tkhp -= aoat
    if 0 >= tkhp:
        print("No")
        break
