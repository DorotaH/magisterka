n, m, k = list(map(int, input().split()))

p = list(map(int, input().split()))
s, c = (
    list([int(x) - 1 for x in input().split()]),
    list([int(x) - 1 for x in input().split()]),
)

cc = [None] * m

for x in range(m):
    who = [y for y in range(n) if s[y] == x]
    # 	print(x, who)
    who.sort(key=lambda y: p[y])
    who.reverse()
    cool = False
    if len(who) >= 2 and p[who[1]] == p[who[0]]:
        cool = True
    if len(who) == 0:
        who = [-1]
    cc[x] = (cool, who[0])

# print(cc)

a = 0
for x in c:
    if 0 == len([y for y in cc if not y[0] and y[1] == x]):
        a = a + 1

print(a)
