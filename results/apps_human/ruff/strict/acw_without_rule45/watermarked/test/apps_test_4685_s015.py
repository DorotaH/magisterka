def main():
    A = list(map(int, input().split()))
    K = int(input())
    A.sort()
    A.append((2**K) * A.pop())
    print((sum(A)))


def __starting_point():
    main()


__starting_point()
