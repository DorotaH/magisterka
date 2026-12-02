n, p, m = list(map(int, input().split()))
flag, t_neg, t_in, d, tot = 0, 0, 0, 1, 0

for _ in range (n):
    ini_d = d
    if flag == 1:
        tot += (t - p)
        if tot < 0:
            t_neg += 1
    d, t = list(map(int, input().split()))
    if flag == 0:
        t_neg = (d - ini_d)
        tot = t_neg * -p
        flag = 1
    else:
        tot += (((d - 1) - ini_d) * -p)
        if tot < 0:
            if tot <= (((d - 1) - ini_d) * -p):
                t_neg += (d - 1) - ini_d
            else:
                x = int(-tot % p)
                y = int(-tot / p)
                t_neg += (y + 1) if x != 0 else y
ini_d = d
tot += (t - p)
if tot < 0:
    t_neg += 1
tot += (-p * ((m) - ini_d))
if tot < 0:
    if tot <= (-p * ((m) - ini_d)):
        t_neg += (m) - ini_d
    else:
        x = int(-tot % p)
        y = int(-tot / p)
        t_neg += (y + 1) if x != 0 else y
print (t_neg) 
    
