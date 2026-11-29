n, a = int(input()), list(map(int,input().split()))

d = dict()
for  i in  a:
    if not i in d:
        d[i] = 1
    else:
        d[i] += 1
d = sorted(d.items(), key=lambda  x:x[0], reverse=True)

m, ans = len(d), 0
flg = True
for  i in  range(m):
    k, v = d[i][0], d[i][1]
    if 0 == ans:
        if v>=4:
            ans = k**2
            flg = True
            break
        elif v >= 2:
            ans = k
    elif v>=2:
        ans *= k
        flg = True
        break
print(ans) if  flg else print(0)
        
