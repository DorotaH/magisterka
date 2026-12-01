#!/usr/bin/env python3
# -*- encoding: utf-8 -*-

import sys


def main():
    n, w = int(sys.stdin.readline()), sys.stdin.readline().split()
    w = [(int(w[i]), i) for i in range(n)]
    p = [i for i in sys.stdin.readline().strip()]
    w.sort()
    res = []
    intro, extro = 0, []
    for pa in p:
        if not pa == "0":
            s = extro.pop()
            res.append(str(s + 1))
        else:
            extro.append(w[intro][1])
            res.append(str(w[intro][1] + 1))
            intro += 1
    print(" ".join(res))


main()
