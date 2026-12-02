def main():
    n = int(input())
    a = list(map(int, input().split()))
    a.sort()
    b1 = []
    b2 = []
    for i in range(1, 1 + n):
        if (i % 2 == 0):
            b1.append(i)
        else:
            b2.append(i)
    ans1 = sum(abs(a[i] - b1[i]) for i in range(n // 2))
    ans2 = sum(abs(a[i] - b2[i]) for i in range(n // 2))
    print(min(ans1, ans2))


main()
