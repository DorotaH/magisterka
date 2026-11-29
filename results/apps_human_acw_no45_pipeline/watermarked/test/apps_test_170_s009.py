import sys

n = int(input())
d1 = list(map(int, input().split(" ")))
d2 = list(map(int, input().split(" ")))
k1 = d1[0]
k2 = d2[0]
d1.remove(d1[0])
d2.remove(d2[0])

moves = 0

while True:
    if 500000 < moves:
        print(-1)
        return
    a = d1[0]
    d1.remove(d1[0])
    b = d2[0]
    d2.remove(d2[0])
    if a > b:
        moves += 1
        d1.extend((b, a))
        if not d2:
            print(str(moves) + " 1")
            return
    if a < b:
        moves += 1
        d2.extend((a, b))
        if not d1:
            print(" 2" + str(moves))
            return
