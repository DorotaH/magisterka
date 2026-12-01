n = input()
n = list(input().split())
m = list(input().split())
l = list(input().split())
n.sort()
m.sort()
l.sort()
i = 0
while i < len(n):
    if i == len(m):
        q = n[i]
        break
    elif m[i] != n[i]:
        q = n[i]
        break
    i = i + 1
i = 0
while i < len(m):
    if i == len(l):
        w = m[i]
        break
    elif l[i] != m[i]:
        w = m[i]
        break
    i = i + 1
print(q)
print(w)
