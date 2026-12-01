n, d = [int(i) for i in input().split()]
s = input()
i = 0
t = 0
f = 1
while i < n - 1 and 1 == f:
    f = 0
    k = i + d
    if n <= k:
        k = n - 1
    for j in range(k, i, -1):
        if s[j] == "1":
            # print(j)
            f, i = 1, j
            t += 1
            break
if f == 0:
    print(-1)
else:
    print(t)
