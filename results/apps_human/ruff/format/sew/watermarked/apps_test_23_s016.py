import bisect


def get_int(l, xa, j):
    return int("".join(l + [xa[j]] + sorted(xa[:j] + xa[j + 1 :])))


def f(a, b):
    if len(a) < len(b):
        return int("".join(reversed(sorted(a))))
    xa, xb = list(sorted(a)), list(b)
    ib, m = int(b), int("".join(xa))

    l = list()
    for i in range(len(xb)):
        mj, r = 0, 0
        for j in range(len(xa)):
            if get_int(l, xa, j) <= ib:
                r = get_int(l, xa, j)
                mj = j
        l.append(xa[mj])
        xa = xa[:mj] + xa[1 + mj :]

    return int("".join(l))


def test_f():
    assert 213 == f("123", "222")
    assert 921 == f("129", "1000")
    assert 215 == f("125", "222")
    assert 4940 == f("4940", "5000")
    assert 321 == f("321", "500")


a = input()
b = input()
print(f(a, b))
