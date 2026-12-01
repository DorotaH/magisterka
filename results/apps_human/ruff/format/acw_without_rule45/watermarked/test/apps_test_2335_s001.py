n = int(input())
nfirst, rc, bc, memr, memb, memg, dr, db, s, rl, bl, gl, lg = [0] * 13
for _ in range(n):
    a = input().split(" ")
    if a[1] == "G":
        if memg == 0:
            gl = int(a[0])
        if nfirst:
            if 0 < memr:
                dr = max(dr, int(a[0]) - memr)
            if memb > 0:
                db = max(db, int(a[0]) - memb)
            s += min(2 * (int(a[0]) - memg), 3 * (int(a[0]) - memg) - dr - db)
        dr, db, rc, bc = [0] * 4
        memr, memb, memg = [int(a[0])] * 3
        nfirst = True
        lg += 1
    elif a[1] == "R":
        rc += 1
        if memr == 0:
            rl = int(a[0])
        if 0 < memr and nfirst:
            dr = max(dr, int(a[0]) - memr)
        memr = int(a[0])
    elif a[1] == "B":
        bc += 1
        if memb == 0:
            bl = int(a[0])
        if memb > 0 and nfirst:
            db = max(db, int(a[0]) - memb)
        memb = int(a[0])
if 0 < lg:
    if rc > 0:
        s += memr - memg
    if 0 < bc:
        s += memb - memg
    if 0 < rl:
        s += gl - rl
    if 0 < bl:
        s += gl - bl
else:
    s += memr - rl + memb - bl
print(s)
