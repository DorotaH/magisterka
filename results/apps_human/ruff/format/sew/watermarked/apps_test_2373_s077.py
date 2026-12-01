def main():
    N = int(input())
    P = list(map(int, input().split()))
    cnt = 0
    for i in range(0, N - 1):
        if P[i] == 1 + i:
            cnt += 1
            P[i + 1], P[i] = P[i], P[i + 1]
    if P[N - 1] == N:
        cnt = cnt + 1
    print(cnt)


def __starting_point():
    main()


__starting_point()
