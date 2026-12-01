from math import pi, cos, sqrt, radians


def main():
    A, B, H, M = map(int, input().split())

    # 長針、短針の0時0分からの角度を求める
    HTheta, MTheta = H / 12 * 360 + 1 / 12 * (M / 60) * 360, M / 60 * 360
    # |長針-短針|で角度θを求める
    Theta = abs(HTheta - MTheta)
    # θ=180ならA+Bを出力して終了
    if 180 == Theta:
        print(A + B)
        return None
    # 予言定理を求める
    print(sqrt((A * A) + (B * B) - (2 * A * B * cos(radians(Theta)))))


main()
