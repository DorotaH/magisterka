from math import sqrt
import itertools

N, P = int(input()), []
for i in range(0, N):
    P.append(list(map(int, input().split())))


def dist(P, Q):
    return sqrt((P[0] - Q[0]) ** 2 + (P[1] - Q[1]) ** 2)


def isFound(R):
    for i, j in itertools.combinations(list(range(0, N)), 2):
        if dist(P[i], P[j]) >= R * 2:
            continue
        ### calculate cross points with 2 circles whose center us Pi, Pj
        x1, y1 = P[i]
        x2, y2 = P[j]
        PM = dist(P[i], P[j]) / 2
        # midP = [(P[i][0] + P[j][0])/2, (P[i][1] + P[j][1])/2]
        xm, ym = (x1 + x2) / 2, (y1 + y2) / 2
        # slope = (-1) * (P[i][0] - P[j][0]) / (P[i][1] - P[j][1])
        # slope = (x2-x1)/(y2-y1) * (-1)
        # vector = (y2-y1), (x1-x2)
        x_ev, y_ev = y2 - y1, x1 - x2
        norm_ev = sqrt(pow(x_ev, 2) + pow(y_ev, 2))
        x_ev, y_ev = x_ev / norm_ev, y_ev / norm_ev
        # ds = sqrt( R**2 - ((dist(P[i], P[j]))/2) ** 2)
        MM = sqrt(pow(R, 2) - pow(PM, 2))

        P1, P2 = [xm + x_ev * MM, ym + y_ev * MM], [xm - x_ev * MM, ym - y_ev * MM]
        # print(P1, P2)

        ### judge each point within circle which P is center, R is radius
        for v in [P1, P2]:
            flg = False
            for p in P:
                if dist(v, p) > 1e-7 + R:  # testcase1
                    flg = True
                    break
            if not flg:
                return True
            else:
                continue

    return False


l, r = 0, 1001

for i in range(0, 100):
    m = (l + r) / 2
    # print(m)
    if isFound(m):
        r = m
    else:
        l = m

print(m)
