def main():
    n, m = map(int, input().split())
    c = list(map(int, input().split()))
    a = list(map(int, input().split()))
    ind = 0
    g = 0
    ret = 0
    while m > ind and g < n:
        if a[ind] >= c[g]:
            ret += 1
            ind += 1
        g += 1
    print(ret)
    return 0


main()
