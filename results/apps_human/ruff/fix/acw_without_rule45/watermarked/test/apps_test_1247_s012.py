t, p = input(), {}
for i in t:
    p[i] = 1 + p.get(i, 0)
s = sum(p[i] % 2 for i in p)
if s < 2 or s % 2 != 0: print('First')
else: print('Second')
