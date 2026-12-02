m = list(input())

d = {}

for c in m:
    if c in d:
        d[c] += 1
    else:
        d[c] = 1

cnt = sum(bool(value % 2)
      for c, value in d.items())
if (cnt and cnt % 2) or not cnt:
    print('First')
else:
    print('Second')
