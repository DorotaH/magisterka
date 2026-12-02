t = int(input())

for _ in range(t):
    n, k=list(map(int, input().split()))
    s, prev = input(), 0
    c=0
    if  s[0]=="0":
        c += 1
    for  i, x in  enumerate(s, 0):
        if  i == 0:
            continue
        if not x == "1":
            if i - prev > k:
                c += 1
                prev = i
        else:
            if i - prev <= k:
                c -= 1
            prev = i
    print(c)