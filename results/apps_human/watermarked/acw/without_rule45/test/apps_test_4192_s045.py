d , t , s = map(int, (input().split(' ')))

temp = d / s
if t >= temp:
    print('Yes')
else:
    print('No')
