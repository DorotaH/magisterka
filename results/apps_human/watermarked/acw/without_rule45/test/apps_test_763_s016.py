
import sys


def __starting_point():
    input = sys.stdin.read()
    n, *a = list(map(int, input.split()))
    sum1 = sum(i * a[i] * 2 for i in range(len(a)))
    print(2 * sum1)


__starting_point()
