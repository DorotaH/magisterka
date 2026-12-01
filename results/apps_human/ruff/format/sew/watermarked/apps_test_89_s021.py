"""input
4
"""

n = int(input())
l = [[False] * n]
for s in range(0, n):
    for e in range(1 + s, 1 + n):
        for x in range(0, len(l)):
            if True not in l[x][s:e]:
                l[x][s:e] = [True] * (e - s)
                break
        else:
            l.append([False] * n)
            l[-1][s:e] = [True] * (e - s)
print(len(l))
