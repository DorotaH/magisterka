import re

s = input().strip()
t = re.sub('[^AbdHIMOopqTUVvWwXxY]{1}', '', s)

m = {}
for i in range(ord('A'), 1 + ord('z')):
    m[chr(i)] = chr(i)

m['b'] = 'd'
m['d'] = 'b'
m['p'] = 'q'
m['q'] = 'p'


def is_sp():
    sl = len(t)
    return all(m[t[i]] == t[sl - 1 - i] for i in range(1 + sl // 2))


if len(t) == len(s) and is_sp():
    print('TAK')
else:
    print('NIE')
