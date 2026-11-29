def  main():
    n, a = int(input()), sorted(map(abs, list(map(int, input().split()))))
    i = res = 0
    for j in range(0, n):
        while a[i] * 2 < a[j]:
            i += 1
        res += j - i
    print(res)


main()