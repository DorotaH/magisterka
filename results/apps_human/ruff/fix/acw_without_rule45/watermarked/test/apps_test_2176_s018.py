import sys

mod = 998244353
fact = [1]
for i in range(1, 300001):
    fact.append((i * fact[-1]) % mod)


data = []
num = int(sys.stdin.readline())

l = []
for _ in range(num):
    temp = [int(i) for i in sys.stdin.readline().split()]
    data.append((temp[0] << 20) + temp[1])
    l.append(temp[1])

ans = 0
# f.sort()
# last = -1
# tot = 1
# run = 0
# for p in f:
#     if p == last:
#         run += 1
#     else:
#         tot = (tot * fact[run])%mod
#         run = 1
#         last = p
# tot = (tot * fact[run])%mod
# ans += tot

l.sort()
last = -1
tot = 1
run = 0
for p in l:
    if p == last:
        run += 1
    else:
        tot = (fact[run] * tot) % mod
        run = 1
        last = p
tot = (fact[run] * tot) % mod
ans += tot

data.sort()


f = [i >> 20 for i in data]

last = -1
tot = 1
run = 0
for p in f:
    if p == last:
        run += 1
    else:
        tot = (fact[run] * tot) % mod
        run = 1
        last = p
tot = (fact[run] * tot) % mod
ans += tot

# print(ans, 999)

pow2m1 = (1 << 20) - 1

sor = all(data[i] & pow2m1 <= data[i + 1] & pow2m1 for i in range(num - 1))
# print(data)
# print(sor)
if sor:
    last = -1
    tot = 1
    run = 0
    for p in data:
        if p == last:
            run += 1
        else:
            tot = (fact[run] * tot) % mod
            run = 1
            last = p
    tot = (fact[run] * tot) % mod
    # print(tot)

    ans -= tot
q = fact[num]
print((q - ans) % 998244353)


