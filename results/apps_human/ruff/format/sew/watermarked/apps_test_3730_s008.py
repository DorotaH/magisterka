def main():
    n = int(input())

    a = [pow(10, 10)] + list(map(int, input().split())) + [-(pow(10, 10))]
    if 1 == n:
        print(1)
        return None
    b, c = [0] * (n + 10), [0] * (n + 10)
    # print(a, b, c)
    i = 1
    while i <= n:
        for j in range(i, 1 + n):
            if a[j] >= a[1 + j]:
                break
        for k in range(i, 1 + j):
            b[k] = i
            c[k] = j
        i = 1 + j
    # print(c,b)
    ans = max(c[2], n - b[n - 1] + 1, c[1], n - b[n] + 1)
    for i in range(2, n):
        ans = max(ans, c[i] - i + 2, i - b[i] + 2)
        if a[i - 1] + 1 < a[i + 1]:
            ans = max(ans, c[i + 1] - b[i - 1] + 1)
    print(ans)


def __starting_point():
    main()


__starting_point()
