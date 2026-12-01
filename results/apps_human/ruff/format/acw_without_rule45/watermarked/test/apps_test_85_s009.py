__author__ = "zhan"

[a1, b1] = [int(i) for i in input().split()]
[a2, b2] = [int(i) for i in input().split()]

q1 = [[a1, b1, 0]]
q2 = [[a2, b2, 0]]
tested_total1 = []
tested_total2 = []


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


while True:
    if 0 < len(q1) and len(q2) > 0:
        total1 = q1[0][1] * q1[0][0]
        total2 = q2[0][1] * q2[0][0]
        if total2 < total1:
            ans = equal(total1, q2)
            if ans:
                print(
                    str(q1[0][2] + ans[2])
                    + "\n"
                    + str(q1[0][0])
                    + " "
                    + str(q1[0][1])
                    + "\n"
                    + str(ans[0])
                    + " "
                    + str(ans[1])
                )
            else:
                if not (q1[0][0] & 1):
                    tt = [q1[0][0] // 2, q1[0][1], q1[0][2] + 1]
                    if not tt[1] * tt[0] in tested_total1:
                        q1.append(tt)
                        tested_total1.append(tt[1] * tt[0])
                        # an = equal(tt[0]*tt[1], q2)
                        # if ans:
                        #    print(str(an[2] + tt[2]) + "\n" + str(tt[0]) + " " + str(tt[1]) + "\n" + str(an[0]) + " " + str(an[1]))
                if q1[0][0] % 3 == 0:
                    tt = [q1[0][0] // 3 * 2, q1[0][1], q1[0][2] + 1]
                    if not tt[1] * tt[0] in tested_total1:
                        q1.append(tt)
                        tested_total1.append(tt[1] * tt[0])
                        # an = equal(tt[0]*tt[1], q2)
                        # if ans:
                        #    print(str(an[2] + tt[2]) + "\n" + str(tt[0]) + " " + str(tt[1]) + "\n" + str(an[0]) + " " + str(an[1]))
                if not (q1[0][1] & 1):
                    tt = [q1[0][0], q1[0][1] // 2, q1[0][2] + 1]
                    if not tt[1] * tt[0] in tested_total1:
                        q1.append(tt)
                        tested_total1.append(tt[1] * tt[0])
                        # an = equal(tt[0]*tt[1], q2)
                        # if ans:
                        #    print(str(an[2] + tt[2]) + "\n" + str(tt[0]) + " " + str(tt[1]) + "\n" + str(an[0]) + " " + str(an[1]))
                if q1[0][1] % 3 == 0:
                    tt = [q1[0][0], 2 * q1[0][1] // 3, q1[0][2] + 1]
                    if not tt[1] * tt[0] in tested_total1:
                        q1.append(tt)
                        tested_total1.append(tt[1] * tt[0])
                        # an = equal(tt[0]*tt[1], q2)
                        # if ans:
                        #    print(str(an[2] + tt[2]) + "\n" + str(tt[0]) + " " + str(tt[1]) + "\n" + str(an[0]) + " " + str(an[1]))
                q1.pop(0)
                q1.sort(key=lambda x: x[1] * x[0], reverse=True)

        elif total2 > total1:
            ans = equal(total2, q1)
            if ans:
                print(
                    str(q2[0][2] + ans[2])
                    + "\n"
                    + str(ans[0])
                    + " "
                    + str(ans[1])
                    + "\n"
                    + str(q2[0][0])
                    + " "
                    + str(q2[0][1])
                )
                break
            else:
                if not (q2[0][0] & 1):
                    tt = [q2[0][0] // 2, q2[0][1], q2[0][2] + 1]
                    if not tt[1] * tt[0] in tested_total2:
                        q2.append(tt)
                        tested_total2.append(tt[1] * tt[0])
                        # an = equal(tt[0]*tt[1], q1)
                        # if ans:
                        #    print(str(an[2] + tt[2]) + "\n" + str(tt[0]) + " " + str(tt[1]) + "\n" + str(an[0]) + " " + str(an[1]))
                if q2[0][0] % 3 == 0:
                    tt = [2 * q2[0][0] // 3, q2[0][1], q2[0][2] + 1]
                    if not tt[1] * tt[0] in tested_total2:
                        q2.append(tt)
                        tested_total2.append(tt[1] * tt[0])
                        # an = equal(tt[0]*tt[1], q1)
                        # if ans:
                        #    print(str(an[2] + tt[2]) + "\n" + str(tt[0]) + " " + str(tt[1]) + "\n" + str(an[0]) + " " + str(an[1]))
                if not (q2[0][1] & 1):
                    tt = [q2[0][0], q2[0][1] // 2, q2[0][2] + 1]
                    if not tt[1] * tt[0] in tested_total2:
                        q2.append(tt)
                        tested_total2.append(tt[1] * tt[0])
                        # an = equal(tt[0]*tt[1], q1)
                        # if ans:
                        #    print(str(an[2] + tt[2]) + "\n" + str(tt[0]) + " " + str(tt[1]) + "\n" + str(an[0]) + " " + str(an[1]))
                if q2[0][1] % 3 == 0:
                    tt = [q2[0][0], q2[0][1] // 3 * 2, q2[0][2] + 1]
                    if not tt[1] * tt[0] in tested_total2:
                        q2.append(tt)
                        tested_total2.append(tt[1] * tt[0])
                        # an = equal(tt[0]*tt[1], q1)
                        # if ans:
                        #    print(str(an[2] + tt[2]) + "\n" + str(tt[0]) + " " + str(tt[1]) + "\n" + str(an[0]) + " " + str(an[1]))
                q2.pop(0)
                q2.sort(key=lambda x: x[1] * x[0], reverse=True)

        else:
            print(
                str(q2[0][2] + q1[0][2])
                + "\n"
                + str(q1[0][0])
                + " "
                + str(q1[0][1])
                + "\n"
                + str(q2[0][0])
                + " "
                + str(q2[0][1])
            )
            break
    else:
        print(-1)
        break
