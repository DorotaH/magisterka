"""input
4
"""

n = int(input())
l = [[False] * n]
for s in range(n):
    for e in range(1 + s, 1 + n):
        for x in range(len(l)):
            if True not in l[x][s:e]:
                l[x][s:e] = (e - s) * [True]
                break
        else:
            l.append([False] * n)
            l[-1][s:e] = (e - s) * [True]
print(len(l))
