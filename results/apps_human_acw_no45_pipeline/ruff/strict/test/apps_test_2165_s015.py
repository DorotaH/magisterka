n, T = list(map(int, input().split(" ")))
r = list()
r.extend(
    (
        list(map(int, input().split(" "))),
        list(map(int, input().split(" "))),
        list(),
    )
)
for i in range(len(r[0])):
    r[2].append((r[0][i], r[1][i]))
r[2].sort(key=lambda x: x[::-1])
for i in range(n):
    r[0][i] = r[2][i][0]
    r[1][i] = r[2][i][1]

fl = True
tau = T * sum(r[0]) > sum(map(lambda x: x[1] * x[0], r[2]))
if tau:
    r[2].reverse()
    fl = False
tau1 = not tau

summ = list()
proi = list()
su = 0
pr = 0
for i in range(n):
    su += r[2][i][0]
    summ.append(su)
    pr += r[2][i][1] * r[2][i][0]
    proi.append(pr)

lev = 0
pra = n - 1
while lev < n - 1 and ((T >= r[2][lev][1] and fl) or (T <= r[2][lev][1] and not fl)):
    lev += 1
test = lev

while lev != pra:
    tau = tau1
    tau1 = summ[(pra + lev) // 2 - 1] * T > proi[(pra + lev) // 2 - 1]
    if tau == tau1:
        lev = (pra + lev) // 2 + 1
    else:
        pra = (pra + lev) // 2
        tau1 = not tau1

tau = T * summ[-1] > proi[-1]
tau1 = summ[max(pra - 1, 0)] * T > proi[max(pra - 1, 0)]
if tau != tau1:
    x = ((summ[max(pra - 1, 0)] * T) - proi[max(pra - 1, 0)]) / (r[2][pra][1] - T)
    x = summ[max(pra - 1, 0)] + x
else:
    tau = tau1
    tau1 = T * summ[max(lev - 2, 0)] > proi[max(lev - 2, 0)]
    if tau != tau1:
        x = ((T * summ[max(lev - 2, 0)]) - proi[max(lev - 2, 0)]) / (
            r[2][max(lev - 1, 0)][1] - T
        )
        x = x + summ[max(lev - 2, 0)]
    else:
        x = 0
        if test in [0, 1]:
            if r[2][0][1] == T:
                x = r[2][0][0]
        else:
            if r[2][test][1] != T:
                test -= 1
            x = summ[test]
            while test > -1 and r[2][test][1] == T:
                test -= 1
            if test != -1:
                x -= summ[test]
print(x)
