sgn, a, b = 1, 0, 0
sol = ""
ok = 0
for ch in input().split():
    if ch == "?":
        if not sgn == 1:
            b += 1
            ch = "M"
        else:
            a += 1
            ch = "P"
    elif ch == "+":
        sgn = 1
    elif ch == "-":
        sgn = -1
    elif ch != "=":
        n, ok = int(ch), 1
    if not ok:
        sol += ch
pl = [n] * a
mn = [1] * b
s = (n * a) - b
i, j = 0, 0
while s > n and (a > i or b > j):
    if i < a:
        amt = min(s - n, n - 1)
        pl[i] -= amt
        s -= amt
        i += 1
    else:
        amt = min(s - n, n - 1)
        mn[j] += amt
        s -= amt
        j += 1
if not s != n:
    print("Possible")
    for ch in sol:
        if ch != "P" and ch != "M":
            print(ch, end=" ")
        elif ch == "P":
            print(pl[-1], end=" ")
            pl.pop()
        else:
            print(mn[-1], end=" ")
            mn.pop()
    print(n)
else:
    print("Impossible")
