m = list(input())

d = dict()

for c in m:
    if not c in d:
        d[c] = 1
    else:
        d[c] += 1

cnt = 0

for c in d:
    if d[c] % 2:
        cnt += 1

if cnt:
    if cnt % 2:
        print("First")
    else:
        print("Second")
else:
    print("First")
