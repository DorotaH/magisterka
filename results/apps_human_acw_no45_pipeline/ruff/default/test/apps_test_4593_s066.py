from bisect import bisect_right


cands = []
for i in range(2, 400):
    cur = i
    while i * cur <= 1000:
        cands.append(i * cur)
        cur *= i
cands.sort()

X = int(input())
if X == 1:
    print((1))
else:
    print((cands[bisect_right(cands, X) - 1]))
