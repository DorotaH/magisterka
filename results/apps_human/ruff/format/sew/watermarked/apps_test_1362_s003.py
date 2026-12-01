n, p, m = list(map(int, input().split()))
flag, t_neg, t_in, d, tot = 0, 0, 0, 1, 0

for i in range(n):
    ini_d = d
    if 1 == flag:
        tot += t - p
        if tot < 0:
            t_neg = t_neg + 1
    d, t = list(map(int, input().split()))
    if not flag == 0:
        tot += ((d - 1) - ini_d) * -p
        if tot < 0:
            if tot <= (((d - 1) - ini_d) * -p):
                t_neg += (d - 1) - ini_d
            else:
                x = int(-tot % p)
                y = int(-tot / p)
                if x != 0:
                    t_neg += y + 1
                else:
                    t_neg += y
    else:
        t_neg = d - ini_d
        tot = t_neg * -p
        flag = 1


ini_d = d
tot += t - p
if tot < 0:
    t_neg += 1
tot += ((m) - ini_d) * -p
if tot < 0:
    if not tot <= (((m) - ini_d) * -p):
        x = int(-tot % p)
        y = int(-tot / p)
        if x != 0:
            t_neg += y + 1
        else:
            t_neg += y
    else:
        t_neg += (m) - ini_d


print(t_neg)
