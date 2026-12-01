n, m = map(int, input().split())
aa = list(map(int, input().split()))

homework = sum(aa, 0)


if not n < homework:
    print(n - homework)
else:
    print(-1)
