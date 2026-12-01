def main():
    n, k = list(map(int, input().split()))
    if n % k == 0:
        print(k + n)
    else:
        print((1 + (n // k)) * k)


main()
