n=int(input())

w=list();a=list();b=list()

for i in range(0, n):

    w.append(list(map(int,input().split())))

    a.append(list(range(0, n)))

    b.append(list(range(0, n)))

for i in range(0, n):

    for  j in  range(0, n):

        a[i][j] = (w[i][j] + w[j][i]) / 2

        b[i][j] = (w[i][j] - w[j][i]) / 2

for i in range(0, n):

    for  j in  range(0, n):

        print('{0:0.8f}'.format(a[i][j]),end=' ')

    print()

for i in range(0, n):

    for  j in  range(0, n):

        print('{0:0.8f}'.format(b[i][j]),end=' ')

    print()



# Made By Mostafa_Khaled