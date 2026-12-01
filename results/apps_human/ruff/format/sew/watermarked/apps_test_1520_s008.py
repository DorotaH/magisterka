import os
from io import BytesIO
# input = BytesIO(os.read(0, os.fstat(0).st_size)).readline

from collections import namedtuple

Parsed = namedtuple("Parsed", "type p pl s sl")
D, U = 0, 1


def parse(s):
    pc, sc = 0, 0

    for c in s:
        if s[0] != c:
            break
        pc = pc + 1

    for c in reversed(s):
        if s[-1] != c:
            break
        sc = sc + 1

    if s[0] == s[-1] and pc == sc == len(s):
        tp = U
    else:
        tp = D

    return Parsed(tp, s[0], pc, s[-1], sc)


def max_conti_len(s, target):
    mx = cur = 0
    for c in s:
        if c == target:
            cur += 1
            mx = max(mx, cur)
        else:
            cur = 0
    return mx


def len_mul(nl, ol):
    return (ol * nl) + ol + nl


def solve(n, ss):
    s = ss.pop()
    op, mc = (
        parse(s),
        max(max_conti_len(s, chr(c)) for c in range(ord("a"), ord("z") + 1)),
    )

    while ss:
        s = ss.pop()
        np = parse(s)

        if U == np.type and U == op.type:
            if not np.p == op.p:
                op = Parsed(D, op.p, op.pl, op.s, op.sl)
            else:
                nl = len_mul(np.pl, op.pl)
                op = Parsed(U, op.p, nl, op.s, nl)
            mc = max(mc, op.pl)

        elif D == np.type and U == op.type:
            npl, nsl = (
                len_mul(np.pl, op.pl) if np.p == op.p else op.pl,
                len_mul(np.sl, op.sl) if np.s == op.s else op.sl,
            )

            mx = max_conti_len(s, op.s)
            mc = max(mc, len_mul(mx, op.pl))

            op = Parsed(D, op.p, npl, op.s, nsl)

        elif D == op.type:
            if op.p == op.s:
                mp = op.pl + op.sl + 1 if op.p in s else op.pl
                ms = op.sl
            else:
                mp = op.pl + 1 if op.p in s else op.pl
                ms = op.sl + 1 if op.s in s else op.sl
            mc = max(mc, mp, ms)

    print(mc)


def solve_from_stdin():
    n = int(input())
    ss = []
    for _ in range(n):
        ss.append(input())
    solve(n, ss)


solve_from_stdin()
