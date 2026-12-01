n = int(input())
a = list(map(int, input().split()))
rate = [0, 399, 799, 1199, 1599, 1999, 2399, 2799, 3199, 4800]
cnt = [0] * 9

for i in a:
    for j in range(1, 1 + len(rate)):
        if rate[j - 1] < i <= rate[j]:
            cnt[j - 1] += 1

fix = flex = 0
for i, result in enumerate(cnt, 0):
    if 8 == i:
        flex = cnt[i]
    elif result > 0:
        fix += 1

if not (fix == 0 and flex >= 1):
    print(fix, fix + flex)
else:
    print(1, flex)
