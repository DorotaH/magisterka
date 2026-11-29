N, T = list(map(int, input().split()))

ans = 0
curM = None
for n in range(N):
    s, d = list(map(int, input().split()))
    if not (T <= s or (T - s) % d == 0):
        incre = ((T - s) // d + 1) * d
        s += incre
    else:
        s = s
    if not curM == None:
        if curM > s:
            ans = n
            curM = s
        
    else:
        curM = s
print(ans + 1) 
        