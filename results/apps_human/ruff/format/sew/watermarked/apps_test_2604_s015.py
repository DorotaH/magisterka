from sys import stdin, stdout
from math import sqrt


def main():
    rayon, croute = map(int, stdin.readline().split())
    nbSaus, diff = int(stdin.readline()), rayon - croute
    total = 0
    for _ in range(0, nbSaus):
        x, y, r = map(int, stdin.readline().split())
        dist = sqrt(x**2 + y**2)
        distMin, distMax = dist - r, dist + r
        if (
            distMin >= diff
            and distMax >= diff
            and rayon >= distMin
            and rayon >= distMax
        ):
            total += 1

    stdout.write(str(total))


main()
