n = int(input())
our = list(map(int, input().split()))
tab = set()
res = 0
for elem in our:
    if not elem in tab:
        tab.add(elem)
    else:
        tab.discard(elem)
    res = max(res, len(tab))
print(res)
