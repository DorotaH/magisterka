
n = int(input())

a = list(map(int, input().split()))

lis = 31 * [0]

for i in a:

    for j in range(31):

        if i & (2**j) > 0:
            lis[j] += 1


nmax = 0
maxind = 0
for ind, i in enumerate(a):

    for j in range(31):

        if 2 <= lis[j]:

            i |= 2**j
            i -= 2**j

    if i > nmax:
        nmax = i
        maxind = ind

ans = [a[maxind]]

ans.extend(a[i] for i in range(n) if i != maxind)
print(" ".join(map(str, ans)))
