def chk(a, q, n):
    l, m = a[0], a[n - 1]
    if q >= l and m >= q:
        return "Yes"
    return "No"


def main():
    n, q = list(map(int, input().split()))
    A = list(map(int, input().split()))
    A.sort()
    while q > 0:
        q = q - 1
        ques = int(input())
        print(chk(A, ques, n))


def __starting_point():
    main()


__starting_point()
