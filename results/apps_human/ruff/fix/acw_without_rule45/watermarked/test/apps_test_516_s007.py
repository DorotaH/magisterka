a, b = map(int, input().split())
s = input()
t = input()
sl = len(s)
tl = len(t)
mask = []
best = 0
besti = 0
for i in range(tl - sl + 1):
    eq = sum(bool(t[i + j] == s[j])
         for j in range(sl))
    if best < eq:
        best = eq
        besti = i
for j in range(sl):
    if t[besti + j] != s[j]:
        mask.append(1 + j)
print(sl - best)
for i in mask:
    print(i, end=' ')
