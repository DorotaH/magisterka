def main():
    def calc_grundy(x, k):
        while 1:
            if k > x:
                return 0
            rem, quot = x % k, x // k
            if rem == 0:
                return quot
            else:
                if rem <= quot + 1:
                    x -= quot + 1
                else:
                    x = quot * k + (rem % (quot + 1))

    n = int(input())
    ab = []
    for _ in [0] * n:
        ab.append(list(map(int, input().split())))

    grundy = 0
    for a, b in ab:
        grundy ^= calc_grundy(a, b)

    print((["Aoki", "Takahashi"][grundy > 0]))


main()
