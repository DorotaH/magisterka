from collections import defaultdict

n = int(input())
s1 = input()
s2 = input()

occ = defaultdict(int)

for i in s2:
    occ[int(i)] += 1


def find_min(x):
    nonlocal occ
    for i in range(x, 10):
        if occ[i] > 0:
            occ[i] -= 1
            return i
    for i in range(0, x):
        if occ[i] > 0:
            occ[i] -= 1
            return i


mn = 0
for i in s1:
    y = find_min(int(i))
    if int(i) > y:
        mn += 1

print(mn)

for i in s2:
    occ[int(i)] += 1


def find_closest(x):
    nonlocal occ
    for i in range(1 + x, 10):
        if occ[i] > 0:
            occ[i] -= 1
            return i
    for i in range(0, 1 + x):
        if occ[i] > 0:
            occ[i] -= 1
            return i


mx = 0
for i in s1:
    y = find_closest(int(i))
    if int(i) < y:
        mx += 1

print(mx)
