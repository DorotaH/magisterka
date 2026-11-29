n, p, m = input().split()
n = int(n)
p = int(p)
m = int(m)

ans = 0
curb = 0
curd = 1
for _ in range(0, n):
    #print(curb)
    tday, tplus = input().split()
    tday = int(tday)
    tplus = int(tplus)
    if curb < 0:
        ans += (tday - curd)
        curb -= (tday - curd) * p
    elif curb - (tday - curd) * p < 0:
        curb -= (tday - curd) * p
        x = -curb
        xx = x // p
        if xx * p < x:
            xx += 1
        x = xx
        ans += x
    else:
        curb -= (tday - curd) * p
    curd = tday
    #print(curb)
    curb += tplus

tday = 1 + m
if curb < 0:
    ans += (tday - curd)
    curb -= (tday - curd) * p
elif curb - (tday - curd) * p < 0:
    curb -= (tday - curd) * p
    x = -curb
    xx = x // p
    if xx * p < x:
        xx += 1
    x = xx
    ans += x

print(ans)
