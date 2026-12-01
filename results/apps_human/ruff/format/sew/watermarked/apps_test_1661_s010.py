def main():
    n, m = map(int, input().split())
    c, a = list(map(int, input().split())), list(map(int, input().split()))
    ind = g = 0
    ret = 0
    while m > ind and n > g:
        if a[ind] >= c[g]:
            ret += 1
            ind += 1
        g += 1
    print(ret)
    return 0


main()
