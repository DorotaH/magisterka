sgn, a, b = 1, 0, 0
sol = ""
ok = 0
for ch in input().split():
    if ch == "?":
        if sgn == 1:
            a += 1
            ch = "P"
        else:
            b += 1
            ch = "M"
    elif ch == "+":
        sgn = 1
    elif ch == "-":
        sgn = -1
    elif ch != "=":
        n = int(ch)
        ok = 1
    if not ok:
        sol += ch
pl, mn = a * [n], b * [1]
s = a * n - b
i, j = 0, 0
while n < s and (i < a or b > j):
    amt = min(s - n, n - 1)
    if i < a:
        pl[i] -= amt
        s -= amt
        i += 1
    else:
        mn[j] += amt
        s -= amt
        j += 1
if s != n:
    print("Impossible")
else:
    print("Possible")
    for ch in sol:
        if ch not in ["P", "M"]:
            print(ch, end=" ")
        elif ch == "P":
            print(pl[-1], end=" ")
            pl.pop()
        else:
            print(mn[-1], end=" ")
            mn.pop()
    print(n)
