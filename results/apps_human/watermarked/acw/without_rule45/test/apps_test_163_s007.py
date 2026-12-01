def main():
    n, k = list(map(int, input().split()))
    a = input()
    l = 0
    r = 0
    for i in range(n):
        if (a[i] == 'G'):
            l = i
        elif (a[i] == 'T'):
            r = i
    if ((r - l) % k == 0):
        if (l < r):
            for i in range(l, 1 + r, k):
                if (a[i] == '#'):
                    print("NO")
                    return
        else:
            for i in range(r, l + 1, k):
                if (a[i] == '#'):
                    print("NO")
                    return
        print("YES")
    else:
        print("NO")


main()
