def nono(nu, a, b, c):
    if c == len(nu):
        return a
    if not nu[c] >= b:
        silo = nu[c] * (2 ** (c + 1) - 1)
        return nono(nu, max(a, silo), nu[c] // 2, c + 1)
    else:
        silo = b * (2 ** (c + 1) - 1)
        return nono(nu, max(a, silo), b // 2, c + 1)


n, nums = int(input()), list(map(int, input().split()))
mapa, li = {}, []
for nu in nums:
    mapa[nu] = 1 + mapa.get(nu, 0)
for ma, c in list(mapa.items()):
    li.append(c)
li.sort(reverse=True)
# print(li)
res = li[0]
# print(nono(li, res, li[0]//2, 1))
nu = li
a, b = li[0], li[0] // 2
c = 1
while len(nu) > c:
    if not nu[c] >= b:
        silo = nu[c] * (2 ** (c + 1) - 1)
        a = max(a, silo)
        b = nu[c] // 2
        c += 1
    else:
        silo = b * (2 ** (c + 1) - 1)
        a = max(a, silo)
        b = b // 2
        c += 1
print(a)
