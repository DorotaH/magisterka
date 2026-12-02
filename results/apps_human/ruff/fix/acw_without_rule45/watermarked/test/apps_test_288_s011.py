n = int(input())

l = [0, 1, 2]
k = 2
m = 1

while k < n:
    k = k + l[m]
    m = 1 + m
    l.append(k)

if k > n:
    m = m - 1

print(m)
