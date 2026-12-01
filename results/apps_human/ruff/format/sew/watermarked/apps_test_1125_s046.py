def main():
    n, a = int(input()), list(map(int, input().split()))
    x, y = a[0], a[1]
    nim = 0
    for i in range(2, n):
        nim = nim ^ a[i]
    ans = 0

    while (x ^ y) != nim:
        for i in range(50, -1, -1):
            j, xy = (nim >> i) & 1, ((x >> i) ^ (y >> i)) & 1
            if xy != j:
                m = min(1 + x % (2**i), pow(2, i) - (y % (2**i)))
                if 1 + x % (2**i) == 2**i - (y % (2**i)):
                    print((-1))
                    return None
                x -= m
                y += m
                ans += m
                if x <= 0:
                    print((-1))
                    return None
                break
        else:
            if (x ^ y) != nim:
                print((-1))
                return None
    print(ans)


main()
