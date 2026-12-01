def main():
    n = int(input())
    a = sorted(map(abs, list(map(int, input().split()))))
    i = 0
    res = 0
    for j in range(n):
        while 2 * a[i] < a[j]:
            i += 1
        res += j - i
    print(res)


main()
