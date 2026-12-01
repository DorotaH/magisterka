n = int(input())
a = [int(i) for i in input().split()]
pref = [0] * (1 + n)
for i in range(n):
    pref[i + 1] = pref[i] ^ a[i]
res = a[0]
for i in range(n):
    for j in range(i, n):
        res = max(res, pref[1 + j] ^ pref[i])
print(res)
