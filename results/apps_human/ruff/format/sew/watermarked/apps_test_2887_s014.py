# cook your dish here
n = int(input())
v = list(map(int, input().split()))
t = list(map(int, input().split()))
m = list()
for i in range(0, n):
    s = 0
    for j in range(0, i + 1):
        e = v[j]
        v[j] = v[j] - t[i]
        if v[j] < 0:
            v[j] = 0
        loss = e - v[j]
        s = s + loss
    m.append(s)
print(*m)
