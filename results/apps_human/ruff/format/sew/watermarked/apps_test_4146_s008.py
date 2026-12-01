import collections

n = int(input())
lsp = list(map(int, input().split()))
lse = []
lso = []
for i in range(0, n):
    if i % 2 == 0:
        lse.append(lsp[i])
    else:
        lso.append(lsp[i])

countere = collections.Counter(lse)
countero = collections.Counter(lso)

valuee = sorted(list(countere.values()), reverse=True) + [0]
valueo = sorted(list(countero.values()), reverse=True) + [0]

keyse = list()
for i in countere.keys():
    if valuee[0] == countere[i]:
        keyse.append(i)
keyso = list()
for i in countero.keys():
    if valueo[0] == countero[i]:
        keyso.append(i)
factor = 0
if len(keyse) == 1 and len(keyso) == 1 and keyse == keyso:
    factor = min(valuee[0] - valuee[1], valueo[0] - valueo[1])

print(n - valuee[0] - valueo[0] + factor)
