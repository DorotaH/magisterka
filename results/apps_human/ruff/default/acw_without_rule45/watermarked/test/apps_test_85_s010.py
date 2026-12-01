__author__ = "zhan"

[a1, b1] = [int(i) for i in input().split()]
[a2, b2] = [int(i) for i in input().split()]

q = [[[a1, b1, 0]], [[a2, b2, 0]]]
total = [0, 0]
tested = [[], []]


def equal(t, q):
    lo = 0
    hi = len(q)
    while True:
        if lo >= hi:
            return False
        m = (lo + hi) // 2
        p = q[m]
        temp = p[1] * p[0]
        if t == temp:
            return [p[0], p[1], p[2]]
        if t < temp:
            lo = 1 + m
        elif t > temp:
            hi = m


def expand(i):
    ans = equal(total[i], q[(i + 1) % 2])
    if ans:
        print(
            str(q[i][0][2] + ans[2])
            + "\n"
            + str(q[i][0][0])
            + " "
            + str(q[i][0][1])
            + "\n"
            + str(ans[0])
            + " "
            + str(ans[1])
        )
    else:
        if not (q[i][0][0] & 1):
            tt = [q[i][0][0] // 2, q[i][0][1], 1 + q[i][0][2]]
            if not tt[1] * tt[0] in tested[i]:
                q[i].append(tt)
                tested[i].append(tt[1] * tt[0])
        if q[i][0][0] % 3 == 0:
            tt = [q[i][0][0] // 3 * 2, q[i][0][1], 1 + q[i][0][2]]
            if not tt[1] * tt[0] in tested[i]:
                q[i].append(tt)
                tested[i].append(tt[1] * tt[0])
        if not (q[i][0][1] & 1):
            tt = [q[i][0][0], q[i][0][1] // 2, 1 + q[i][0][2]]
            if not tt[1] * tt[0] in tested[i]:
                q[i].append(tt)
                tested[i].append(tt[1] * tt[0])
        if q[i][0][1] % 3 == 0:
            tt = [q[i][0][0], 2 * q[i][0][1] // 3, 1 + q[i][0][2]]
            if not tt[1] * tt[0] in tested[i]:
                q[i].append(tt)
                tested[i].append(tt[1] * tt[0])
        q[i].pop(0)
        q[i].sort(key=lambda x: x[1] * x[0], reverse=True)


while True:
    if 0 < len(q[0]) and 0 < len(q[1]):
        total[0] = q[0][0][1] * q[0][0][0]
        total[1] = q[1][0][1] * q[1][0][0]
        if total[0] > total[1]:
            expand(0)
        elif total[0] < total[1]:
            expand(1)
        else:
            print(
                str(q[0][0][2] + q[1][0][2])
                + "\n"
                + str(q[0][0][0])
                + " "
                + str(q[0][0][1])
                + "\n"
                + str(q[1][0][0])
                + " "
                + str(q[1][0][1])
            )
            break
    else:
        print(-1)
        break
