# cook your dish here
n = int(input())
v = list(map(int, input().split()))
t = list(map(int, input().split()))
m = []
for i in range(n):
    s = 0
    for j in range(i + 1):
        e = v[j]
        v[j] = v[j] - t[i]
        v[j] = max(v[j], 0)
        loss = e - v[j]
        s = loss + s
    m.append(s)
print(*m)
            
