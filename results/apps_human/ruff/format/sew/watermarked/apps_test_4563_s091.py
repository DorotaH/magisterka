from sys import stdin


def main():
    # 入力
    readline = stdin.readline
    n = int(readline())
    for i in range(0, n):
        if not i == 0:
            t_i, a_i = map(int, readline().split())
            tmp1 = (t + t_i - 1) // t_i
            tmp2 = (a + a_i - 1) // a_i
            x = max(tmp1, tmp2)
            t = t_i * x
            a = a_i * x
        else:
            t, a = map(int, readline().split())

    print(t + a)


def __starting_point():
    main()


__starting_point()
