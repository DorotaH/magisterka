def main():
    import sys
    input=sys.stdin.buffer.readline

    N = int(input())
    win = 0
    for _ in range(N):
        a, k=list(map(int, input().split()))
        while True:
            if  a < k:
                g = 0
                break
            if  a % k == 0:
                g=a//k
                break
            d = 1 + (a//k)
            a -= d * ((a - k * (a//k)) // d)
            if a < k:
                g=0
                break
            if a % k == 0:
                g=a//k
                break
            a -= d

        win ^= g
    if not win:
        print('Aoki')
    else:
        print('Takahashi')


def __starting_point():
    main()

__starting_point()
