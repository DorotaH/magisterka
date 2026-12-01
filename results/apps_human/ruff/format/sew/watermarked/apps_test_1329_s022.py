n = int(input())
if n == 1:
    print(0)
    return
a = [0] * (1 + n)


def pf(n):
    a = list()
    while 0 == n % 2:
        a.append(2)
        n = n // 2
    f = 3
    while f * f <= n:
        if not n % f == 0:
            f += 2
        else:
            a.append(f)
            n //= f
    if 1 != n:
        a.append(n)
    return a


for i in range(2, 1 + n):
    x = pf(i)
    for j in x:
        a[j] += 1
b = 5 * [0]  # 3,5,15,25,75
for i in a:
    if i >= 74:
        b[4] += 1
    elif i >= 24:
        b[3] += 1
    elif i >= 14:
        b[2] += 1
    elif i >= 4:
        b[1] += 1
    elif i >= 2:
        b[0] += 1
for i in range(0, 4):
    b[3 - i] += b[4 - i]
ans = 0
ans += b[1] * (b[1] - 1) // 2 * (b[0] - 2)
ans += b[2] * (b[1] - 1)
ans += b[3] * (b[0] - 1)
ans += b[4]
print(ans)
