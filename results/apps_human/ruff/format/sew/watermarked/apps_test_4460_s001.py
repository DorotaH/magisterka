a = list(map(int, input().split()))
for i in range(len(a)):
    if 0 == a[i]:
        print(1 + i)
