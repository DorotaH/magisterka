n, a = int(input()), [int(x) for x in input().split()]
for  i in  range(n):
    for  j in  range(n):
        for k in range(n):
            if 1 + a[i]==a[j] and 1 + a[j]==a[k]:
                print('YES')
                return
print('NO')

