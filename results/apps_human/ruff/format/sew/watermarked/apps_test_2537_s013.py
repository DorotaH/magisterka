def ain():
    return list(map(int, input().split()))


# for _ in range( int(input()) ):
# n = int(input())
# python3 g.py

for _ in range(0, int(input())):
    s, t = input(), input()
    p, fl = input(), False
    i = 0
    for x in s:
        while i < len(t) and x != t[i]:
            i = i + 1
        if i == len(t):
            fl = True
            break
        i = i + 1
    if not fl:
        for x in t:
            if s.count(x) + p.count(x) < t.count(x):
                # print( x , s.count(x), p.count(x) , t.count(x)  )
                print("NO")
                fl = True
                break
        if not fl:
            print("YES")
    else:
        print("NO")
