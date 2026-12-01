def main():
    n, k = list(map(int, input().split()))

    x = float("+inf")
    for r in range(1, k):
        if 0 != n % r:
            continue

        q = n // r
        x = min(x, q * k + r)

    print(x)


main()
