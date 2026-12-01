import bisect, collections, copy, heapq, itertools, math, string
import sys


def I():
    return int(sys.stdin.readline().rstrip())


def MI():
    return list(map(int, sys.stdin.readline().rstrip().split()))


def LI():
    return list(map(int, sys.stdin.readline().rstrip().split()))


def S():
    return sys.stdin.readline().rstrip()


def LS():
    return list(sys.stdin.readline().rstrip().split())


from collections import deque, defaultdict, Counter
import heapq
from functools import reduce
import numpy as np
from math import sqrt


class Vector:
    def __init__(self, ls):
        """
        ls ... list
        """
        self.vec = ls

    def __len__(self):
        return len(self.vec)

    def __getitem__(self, idx):
        return self.vec[idx]

    def __repr__(self):
        return f"Vector({self.vec})"

    def add(self, vec):
        """
        vec ... vector class
        """
        assert len(self) == len(vec)
        ret = [a + b for a, b in zip(self.vec, vec.vec)]
        return Vector(ret)

    def sub(self, vec):
        """
        vec ... vector class
        """
        assert len(self) == len(vec)
        ret = [a - b for a, b in zip(self.vec, vec.vec)]
        return Vector(ret)

    def mul(self, vec):
        """
        vec ... vector class
        """
        assert len(self) == len(vec)
        ret = [a * b for a, b in zip(self.vec, vec.vec)]
        return Vector(ret)

    def norm(self):
        tmp = sum([x * x for x in self.vec])
        return sqrt(tmp)


def norm(vec):
    """
    vec ... Vector class
    """
    return vec.norm()


def cross(a, b):
    """
    Outer product for 2d
    a,b ... Vector class
    """
    assert len(a) == 2 and len(b) == 2
    first, second = a[0] * b[1], a[1] * b[0]
    return first - second


def dot(a, b):
    return sum(a.mul(b), 0)


EPS = 1e-10


def is_ccw(p0, p1, p2):
    """
    p1-p0に対してp2-p0が`基本的に`反時計回りならばTrueを返す。
    同一直線上にあってもconvex hulをつくるのには含めて良いので、popする必要はない、したがってFalseをァ得すことにする
    """
    a, b = p1.sub(p0), p2.sub(p0)
    if not cross(a, b) > EPS:
        # 'COUNTER_CLOCKWISE'
        return False
        # 時計回り、同一直線上の場合,popする必要はないのでFalse
    else:
        return True
    # # つまり下記のようなこと
    # elif cross(a, b) < -EPS:
    #     # 'CLOCKWISE'
    #     return False
    # else:
    #     return False  # 同一直線上にあるとかそういう場合


# andrewのアルゴリズムで凸包を求める。
# このアルゴリズムの挙動はP403を見るとわかりやすい。
# また凸包でなくなったときに点を取り除いていく作業はP402の下から7行目に示しされている。


def convex_hull(points: list):
    points.sort(key=lambda x: (x[0], x[1]))
    if len(points) < 3:
        # 点が2点しかないならば線しかないが、
        # 今回は制約によりこうなる状況はないので無視する。
        ...

    # 凸包の上部(イメージはP403の図)
    conv_upper = [points[0], points[1]]  # 初期値として最初の二点が与えられます。
    for p in points[2:]:
        # 反時計回りである限りは
        while len(conv_upper) >= 2 and is_ccw(conv_upper[-2], conv_upper[-1], p):
            # conv_upper[-1]は凸包を作る点ではないので捨てる
            conv_upper.pop()
        conv_upper.append(p)

    # 凸包の下部
    points = points[::-1]
    conv_lower = [points[0], points[1]]
    for p in points[2::]:
        # 反時計回りである限りは
        while len(conv_lower) >= 2 and is_ccw(conv_lower[-2], conv_lower[-1], p):
            conv_lower.pop()
        conv_lower.append(p)

    # また、出力は反時計回りにしたい。
    # conv_upperもconv_lowerも時計回りになっているので結合して引っくり返せばよい
    # ただしアルゴリズムの性質上、ソートしたときに端にある点はだぶるので削除する
    ret = conv_upper[1:-1] + conv_lower

    return ret[::-1]


def main():
    N, points = I(), []
    for i in range(N):
        points.append(Vector(list(MI())))
    ans = convex_hull(points)

    # print result
    # 凸多角形の頂点で最も下にあるものの中でもっとも左にある頂点から順に、反時計回りで出力してくださいというのが一番面倒

    X, dist_list = len(ans), []
    for i in range(X):
        for j in range(0, X):
            dist = ((ans[i][0] - ans[j][0]) ** 2 + (ans[i][1] - ans[j][1]) ** 2) ** 0.5
            dist_list.append((dist, i, j))
    dist_list.sort(key=lambda tup: tup[0], reverse=True)
    x_, y_ = (
        (ans[dist_list[0][1]][0] + ans[dist_list[0][2]][0]) / 2,
        (ans[dist_list[0][1]][1] + ans[dist_list[0][2]][1]) / 2,
    )
    max_dist, cnt = dist_list[0][0] / 2, 0
    for a in ans:
        ran = pow((a[0] - x_) ** 2 + (a[1] - y_) ** 2, 0.5)
        if ran > max_dist:
            break
        cnt += 1
    if cnt == X:
        print(max_dist)
        return None
    dif_list = list()
    for i in range(X):
        for j in range(0, X):
            for k in range(0, X):
                if i == j or j == k or i == k:
                    continue
                ra, rb = (
                    np.array([ans[i][0], ans[i][1]]),
                    np.array([ans[j][0], ans[j][1]]),
                )
                rc = np.array([ans[k][0], ans[k][1]])

                A, B = np.dot(rb - rc, rb - rc), np.dot(rc - ra, rc - ra)
                C = np.dot(ra - rb, ra - rb)

                T, U = A * (B + C - A), B * (C + A - B)
                W = C * (A + B - C)

                rcc = ((T * ra) + (U * rb) + (W * rc)) / (T + U + W)
                px, py = rcc[0], rcc[1]
                dif, cnt_ = pow((px - ans[i][0]) ** 2 + (py - ans[i][1]) ** 2, 0.5), 0
                for a in ans:
                    ran = ((a[0] - px) ** 2 + (a[1] - py) ** 2) ** 0.5
                    if dif < ran:
                        break
                    cnt_ += 1
                if X == cnt_:
                    dif_list.append(dif)
    print((min(dif_list)))


def __starting_point():
    main()


__starting_point()
