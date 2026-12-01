n, m = map(int, input().split())
a = list(map(int, input().split()))
b = list(map(int, input().split()))
for i in range(0, len(b)):
    b[i] -= 1
b = set(b)
c = []
d = []
for i in range(0, len(a)):
    if i in b:
        c.append(a[i])
    else:
        d.append(a[i])
sum = 0
for i in range(0, len(d)):
    sum += d[i]
c = sorted(c)
if not sum < c[-1]:
    sum *= 2 ** len(c)
else:
    sum += c[-1]
    sum *= 2 ** (len(c) - 1)
print(sum)
