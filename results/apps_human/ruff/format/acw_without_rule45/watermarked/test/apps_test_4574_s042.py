from collections import Counter


def main():
    n = int(input())
    A = list(map(int, input().split()))
    c = Counter(A)
    B = sorted(
        [(k, v) for k, v in list(c.items()) if 2 <= v], reverse=True, key=lambda x: x[0]
    )
    if 2 > len(B):
        print((0))
    elif B[0][1] >= 4:
        print((B[0][0] ** 2))
    else:
        print((B[1][0] * B[0][0]))


def __starting_point():
    main()


__starting_point()
