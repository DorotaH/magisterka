def main():
    n, k = int(input()), int(input())
    n = n % 6
    a = [0, 1, 2]
    for i in range(1, n + 1):
        if not (i % 2 == 1):
            a[1], a[2] = a[2], a[1]
        else:
            a[0], a[1] = a[1], a[0]
    print(a[k])


main()
