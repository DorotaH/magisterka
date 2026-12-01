__author__ = "zhan"

[a1, b1] = [int(i) for i in input().split()]
[a2, b2] = [int(i) for i in input().split()]

q = [[[a1, b1, 0]], [[a2, b2, 0]]]
total = [0, 0]
tested = [[], []]


def expand(i):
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
