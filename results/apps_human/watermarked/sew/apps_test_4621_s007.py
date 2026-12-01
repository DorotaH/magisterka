h, w = map(int, input().split())
c = [list(input()) for  i in  range(0, h)]
for  i in  c:
    for j in i:
        print(j, end ='')
    print('')
    for j in i:
        print(j, end ='')
    print('')
