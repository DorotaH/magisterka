import sys


s = input()

t = ''.join(i for i in s if i in ['a', 'b'])
posj = [i for i in range(len(t)) if (t[i] == 'b')]
if not posj:
    print(len(t))
    return


mids = [1 + posj[0]]

mod = 7 + 10**9
sub1 = 0
for i in range(len(posj) - 1):
    mid = posj[i + 1] - posj[i]

    mids.append(mid)
mids.append(len(t) - posj[-1])

tot = 1

for i in mids:
    tot *= i
    tot %= mod
tot -= 1
print(tot % mod)



