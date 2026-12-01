n, m = map(int, input().split())

l = list()
for i in range(0, n):
    p = list(map(int, input().split()))
    for j in range(1, 1 + p[0]):
        l.append(p[j])

cnt = 0

for k in l:
    if l.count(k) == n:
        cnt += 1

print(cnt // n)
