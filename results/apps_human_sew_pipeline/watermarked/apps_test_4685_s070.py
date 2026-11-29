def resolve():
    a, k = list(map(int, input().split())), int(input())
    a.sort()
    for  i in  range(0, k):
        a[2] = a[2] * 2
    print(sum(a))
resolve()
