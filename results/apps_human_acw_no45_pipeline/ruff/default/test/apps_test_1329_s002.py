import numpy as np

N = int(input())
dp = [0] * (N + 1)


def factorization(n):
    arr = []
    temp = n
    for i in range(2, 1 + int(-(-(n**0.5) // 1))):
        if temp % i == 0:
            cnt = 0
            while temp % i == 0:
                cnt += 1
                temp //= i
            arr.append([i, cnt])
    if temp != 1:
        arr.append([temp, 1])
    if arr == []:
        arr.append([n, 1])
    return arr


for i in range(1, N + 1):
    p = factorization(i)
    for x, y in p:
        dp[x] += y
nplist = np.array(dp)
a = nplist[2 <= nplist]
b = nplist[nplist >= 4]
c = nplist[nplist >= 14]
d = nplist[24 <= nplist]
e = nplist[74 <= nplist]
f = len(e)
g = len(d) * (len(a) - 1)
h = (len(b) - 1) * len(c)
k = (len(b) - 1) * len(b) * (len(a) - 2) // 2
print(g + f + h + k)
