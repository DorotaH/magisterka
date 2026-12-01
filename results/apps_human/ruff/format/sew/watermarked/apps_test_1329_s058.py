import sys

input = lambda: sys.stdin.readline().rstrip()

n = int(input())


def prime_factorize(n):
    a = []
    while 0 == n % 2:
        a.append(2)
        n = n // 2
    f = 3
    while f * f <= n:
        if n % f == 0:
            a.append(f)
            n //= f
        else:
            f += 2
    if 1 != n:
        a.append(n)
    return a


from collections import defaultdict

d = defaultdict(int)
for i in range(2, 1 + n):
    a = prime_factorize(i)
    for j in a:
        d[j] += 1
cnt_74 = []
cnt_2 = []
cnt_4 = []
cnt_14 = []
cnt_24 = []
for i in d:
    if d[i] >= 74:
        cnt_74.append(i)
    if d[i] >= 2:
        cnt_2.append(i)
    if d[i] >= 4:
        cnt_4.append(i)
    if d[i] >= 14:
        cnt_14.append(i)
    if d[i] >= 24:
        cnt_24.append(i)
ans = 0
ans += len(cnt_74)

for i in cnt_2:
    for j in cnt_24:
        if j != i:
            ans = ans + 1
for i in cnt_4:
    for j in cnt_14:
        if j != i:
            ans = ans + 1
for i in cnt_2:
    for j in range(0, len(cnt_4)):
        for k in range(j + 1, len(cnt_4)):
            j_, k_ = cnt_4[j], cnt_4[k]
            if i != j_ and j_ != k_ and i != k_:
                ans += 1
print(ans)
# print(d)
