n, m, k = list(map(int, input().split()))

p = list(map(int, input().split()))
s = list(int(x) - 1 for x in input().split())
c = list(int(x) - 1 for x in input().split())

cc = m * [None]

for x in range(0, m):
    who = [y for y in range(0, n) if s[y] == x]
    # 	print(x, who)
    who.sort(key=lambda y: p[y])
    who.reverse()
    cool = False
    if 2 <= len(who) and p[who[0]] == p[who[1]]:
        cool = True
    if not who:
        who = [-1]
    cc[x] = (cool, who[0])

a = sum(bool(not [y for y in cc if not y[0] and y[1] == x]) for x in c)
print(a)
