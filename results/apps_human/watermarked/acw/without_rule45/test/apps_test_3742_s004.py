import sys

inf = 2 ** 30


def solution(a):
    n = len(a)
    m = ((1 + n) >> 1) - sum(v & 1 for v in a)
    f = [[[inf for _ in range(2)] for _ in range(1 + m)] for _ in range(1 + n)]
    f[0][0][0], f[0][0][1] = 0, 0
    for i in range(n):
        for j in range(min(m, i) + 1):
            for k in range(2):
                #sys.stderr.write('f[%d][%d][%d] = %d\n' % (i, j, k, f[i][j][k]));
                # fixed
                if a[i] != 0:
                    t = a[i] & 1 
                    w = 1 if t != k else 0
                    f[i + 1][j][t] = min(w + f[i][j][k], f[i + 1][j][t])
                    continue
                # +1
                if m > j:
                    w = 1 if k != 1 else 0
                    f[i + 1][1 + j][1] = min(w + f[i][j][k], f[i + 1][1 + j][1])
                # +0
                w = 1 if k != 0 else 0
                f[i + 1][j][0] = min(w + f[i][j][k], f[i + 1][j][0])
    return min(f[n][m][0], f[n][m][1])


def main():
    while True:
        try:
            n = int(input().strip())
            a = [int(i) for i in input().strip().split()]
            sys.stdout.write('%d\n' % solution(a))
        except ValueError:
            continue
        except EOFError:
            break


def __starting_point():
    main()


__starting_point()
