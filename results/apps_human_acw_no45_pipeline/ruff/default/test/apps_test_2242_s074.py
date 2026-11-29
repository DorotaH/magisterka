from collections import Counter


def main():
    S = input()
    A = [0] * (1 + (n := len(S)))
    A[1] = (a := int(S[-1])) % 2019
    for i in range(2, 1 + n):
        a += pow(10, i - 1, 2019) * int(S[-i])
        A[i] = a % 2019
    c = Counter(A)
    ans = sum((v - 1) * v // 2 for v in list(c.values()))
    print(ans)


def __starting_point():
    main()


__starting_point()
