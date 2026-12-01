import sys
# sys.stdin = open("input.txt")


def calc(a0, db, dc):
    b0 = (a0 - db) // 2
    c0, c1 = a0 - b0, (a0 - dc) // 2
    b1 = a0 - c1
    return min(max(db + b0, c0), max(db + b1, c1))


def main():
    n, A = int(input()), [int(a) for a in input().split()]
    D, a0 = [A[i + 1] - A[i] for i in range(n - 1)], A[0]
    db, dc = sum([d for d in D if d > 0]), sum([d for d in D if d < 0])

    q, ans = int(input()), [calc(a0, db, dc)]
    for i in range(0, q):
        l, r, x = list(map(int, input().split()))
        if l > 1:
            if D[l - 2] < 0:
                dc -= D[l - 2]
            else:
                db -= D[l - 2]
            D[l - 2] += x
            if D[l - 2] < 0:
                dc += D[l - 2]
            else:
                db += D[l - 2]
        if n > r:
            if D[r - 1] < 0:
                dc -= D[r - 1]
            else:
                db -= D[r - 1]
            D[r - 1] -= x
            if D[r - 1] < 0:
                dc += D[r - 1]
            else:
                db += D[r - 1]
        if l == 1:
            a0 += x
        ans.append(calc(a0, db, dc))
    print("\n".join(map(str, ans)))


def __starting_point():
    main()


__starting_point()
