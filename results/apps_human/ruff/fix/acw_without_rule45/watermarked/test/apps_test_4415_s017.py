from collections import Counter

n = int(input())
l = list(map(int, input().split()))

d = Counter(l)

if max(d.values()) > 2:
    print("NO")
else:
    inc = []
    dec = []

    for i in d:
        inc.append(i)
        if d[i] == 2:
            dec.append(i)
    n1 = len(inc)
    n2 = len(dec)
    print("YES")
    print(n1)
    if n1:
        inc.sort()
        print(*inc)
    else:
        print()

    print(n2)
    if n2:
        dec.sort(reverse=True)
        print(*dec)
    else:
        print()
