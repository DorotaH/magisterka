s = input()
g = "aouien"
g1 = "aouie"
state = 0
ok = True
for el in s:
    if not state == 0:
        if el not in g1:
            ok = False
        state = 0
    else:
        if el in g:
            state = 0
        else:
            state = 1
if state == 1:
    ok = False
if not ok:
    print("NO")
else:
    print("YES")
