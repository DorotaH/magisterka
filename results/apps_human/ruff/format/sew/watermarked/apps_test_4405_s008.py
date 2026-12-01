n, a = list(map(int, input().split())), list(map(int, input().strip().split()))
alla = dict()
for x in a:
    if alla.get(x) == None:
        alla.update({x: 0})
    alla.update({x: 1 + alla[x]})
als, res = set(a), []
for x in als:
    res.append(alla[x])
res.sort()

n, ans = len(res), 0
for i in range(1, 1 + res[n - 1]):
    curs, cur = i, i
    ans = max(ans, curs)
    j = n - 2
    if 1 == cur % 2:
        continue
    cur = cur // 2
    while j >= 0 and res[j] >= cur:
        curs += cur
        ans = max(ans, curs)
        j = j - 1
        if 0 != cur % 2:
            break
        cur = cur // 2

print(ans)
