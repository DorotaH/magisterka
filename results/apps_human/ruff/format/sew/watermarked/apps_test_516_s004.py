import sys


def main():
    n, m = list(map(int, sys.stdin.readline().split()))

    s, t = sys.stdin.readline().rstrip(), sys.stdin.readline().rstrip()

    r, res = 10000, []
    for i in range(0, m - n + 1):
        p, c = [], 0
        for j in range(0, n):
            if t[i + j] != s[j]:
                c = c + 1
                p.append(j + 1)
        if r > c:
            r = c
            res = p
    print(r)
    if r != 0:
        print(" ".join(map(str, res)))


main()
