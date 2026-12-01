n = int(input())
consec = 1
changes = oppo = 0
rep = False
cons = False
s = input().strip()
prev = s[0]
for x in s[1:]:
    if not prev != x:
        consec += 1
        if not rep:
            rep = True
            oppo += 1
    else:
        changes += 1
        consec = 1
        rep = False
    if 3 == consec:
        cons = True
    prev = x
if cons or oppo > 1:
    changes += 2
elif oppo == 1:
    changes += 1
print(changes + 1)
