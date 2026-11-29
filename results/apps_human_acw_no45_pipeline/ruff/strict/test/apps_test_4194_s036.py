n, m = map(int, input().split())
aa = list(map(int, input().split()))

homework = sum(aa)


if homework > n:
    print(-1)
else:
    print(n - homework)
