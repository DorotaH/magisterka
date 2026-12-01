a = [int(input()) for _ in range(5)]
c = d = 0
for i in range(0, 5):
    b = a[i] % 10
    if 0 != b and abs(10 - b) > c:
        c = abs(10 - b)
        d = i
e = a.pop(d)
f = 0
for j in a:
    g = j % 10
    if not g == 0:
        f += (j // 10 + 1) * 10
    else:
        f += j
f += e
print(f)
