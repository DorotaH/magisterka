n = int(input())
l = list(map(int, input().split()))
t = list()
for i in range(0, 100001):
    t.append(0)
w = F = 0
for i in l:
    t[i] += 1
    if 1 == t[i]:
        F += 1
    if w < F:
        w = F
    if 2 == t[i]:
        F -= 1
    if w < F:
        w = F
print(w)
