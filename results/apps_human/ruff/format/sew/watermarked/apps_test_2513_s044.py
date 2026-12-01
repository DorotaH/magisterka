def main():
    # import sys
    # readline = sys.stdin.buffer.readline
    # readlines = sys.stdin.buffer.readlines
    N = int(input())
    L = input()

    A = [None] * (1 + N)
    for a0, a1 in [(0, 0), (0, 1), (1, 0), (1, 1)]:
        A[0] = a0
        A[1] = a1
        for i in range(2, 1 + N):
            a = A[i - 1]
            s = 0 if L[i - 1] == "o" else 1
            # if a == 0:
            #     if s == 0:
            #         A[i] = A[i - 2]
            #     elif s == 1:
            #         A[i] = A[i - 2] ^ 1
            # elif a == 1:
            #     if s == 0:
            #         A[i] = A[i - 2] ^ 1
            #     elif s == 1:
            #         A[i] = A[i - 2]
            A[i] = A[i - 2] ^ (a ^ s)
        am = A[1] ^ (A[0] ^ (L[0] == "x"))
        if A[0] == A[N] and A[N - 1] == am:
            exists = True
            break
    else:
        exists = False

    if not exists:
        print((-1))
    else:
        ans = []
        for i in range(N):
            c = "W" if A[i] else "S"
            ans.append(c)
        print(("".join(ans)))


def __starting_point():
    main()


__starting_point()
