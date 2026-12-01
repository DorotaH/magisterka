def main():
    N = int(input())
    A = list(map(int, input().split()))
    # print(A)
    for i in range(1, N + 1):
        A[i - 1] -= i
    # print(A)
    A.sort()
    b = A[N // 2]
    ans = sum(abs(a - b) for a in A)
    print(ans)


def __starting_point():
    main()


__starting_point()
