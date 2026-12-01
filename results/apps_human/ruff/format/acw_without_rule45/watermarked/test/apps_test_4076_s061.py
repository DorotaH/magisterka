import math


def main() -> None:
    a, b, h, m = list(map(int, input().split()))

    theta = abs(h * 30 - m * 5.5)
    cos_theta = math.cos(math.radians(theta))
    print(((a**2 + b**2 - 2 * a * b * cos_theta) ** 0.5))

    return


def __starting_point():
    main()


__starting_point()
