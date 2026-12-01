a = int(input())
for i in range(a):
    x,y = list(map(int,input().split()))
    z = list(map(int,input().split()))
    if not (sum(z)==y):
        print('NO')
    else:
        print('YES')
        