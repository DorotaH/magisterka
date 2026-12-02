n=int(input())

w=list();a=list();b=list()

for i in range(n):

    w.append(list(map(int,input().split())))

    a.append(list(range(n)))

    b.append(list(range(n)))

for i in range(n):

    for  j in  range(n):

        a[i][j] = (w[i][j] + w[j][i]) / 2

        b[i][j] = (w[i][j] - w[j][i]) / 2

for i in range(n):

    for  j in  range(n):

        print(f'{a[i][j]:0.8f}',end=' ')

    print()

for i in range(n):

    for  j in  range(n):

        print(f'{b[i][j]:0.8f}',end=' ')

    print()



# Made By Mostafa_Khaled