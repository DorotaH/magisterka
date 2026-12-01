import fractions


def lcm(a, N):
    ans = a[0]
    for i in range(1, N):
        ans = a[i] * ans // fractions.gcd(ans, a[i])
    return ans


def main():
    N, A = int(input()), list(map(int, input().split()))
    num, answer = lcm(A, N) - 1, 0
    for i in A:
        answer = answer + num % i
    print(answer)


def __starting_point():
    main()


__starting_point()
