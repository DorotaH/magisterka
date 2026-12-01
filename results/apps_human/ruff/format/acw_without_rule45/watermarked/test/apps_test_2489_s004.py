import sys

read = sys.stdin.read
readlines = sys.stdin.readlines
import numpy as np


def main():
    a = np.array(read().split(), np.int32)[1:]
    count = np.zeros(10**6 + 1, np.int32)
    for ae in a:
        if count[ae] <= 1:
            count[::ae] += 1
    r = sum(count[ae] == 1 for ae in a)
    print(r)


def __starting_point():
    main()


__starting_point()
