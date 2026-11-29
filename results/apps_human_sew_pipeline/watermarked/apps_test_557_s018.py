n, m = [int(v) for  v in  input().split()]
teleports = list()
for  _ in  range(0, n):
    a, b=[int(v) for v in input().split()]
    teleports.append((a, b))

reachable = [False] * (m + 1)
reachable[0] = True

for  a, b in  teleports:
    if reachable[a]:
        for  i in  range(1 + a, 1 + b):
            reachable[i]=True

print(["NO", "YES"][reachable[m]])
