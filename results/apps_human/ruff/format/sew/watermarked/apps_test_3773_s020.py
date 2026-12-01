def main():
    import sys

    input = sys.stdin.buffer.readline

    N = int(input())
    win = 0
    for _ in range(0, N):
        a, k = list(map(int, input().split()))
        while True:
            if a < k:
                g = 0
                break
            elif 0 == a % k:
                g = a // k
                break
            else:
                d = 1 + (a // k)
                a -= d * ((a - k * (a // k)) // d)
                if a < k:
                    g = 0
                    break
                elif 0 == a % k:
                    g = a // k
                    break
                else:
                    a -= d

        win ^= g
    if not win:
        print("Aoki")
    else:
        print("Takahashi")


def __starting_point():
    main()


__starting_point()
