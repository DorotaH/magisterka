n, m=list(map(int, input().split()))
field=[input() for i in range(n)]

if n % 3 == 0:
    size, flag = n // 3, True
    block, stripes = set(), set()
    for i in range(n):
        if  i % size == 0:
            block=set()
        for  j in  range(m):
            block.add(field[i][j])
        if  (i + 1) % size == 0:
            if not len(block) > 1:
                stripes.add(list(block)[0])
            else:
                flag = False
    if len(stripes) != 3:
        flag = False
    if flag:
        print('YES')
        return

if m % 3 == 0:
    size, flag = m // 3, True
    block, stripes = set(), set()
    for j in range(m):
        if  j % size == 0:
            block=set()
        for  i in  range(n):
            block.add(field[i][j])
        if  (j + 1) % size == 0:
            if not len(block) > 1:
                stripes.add(list(block)[0])
            else:
                flag = False
    if len(stripes) != 3:
        flag = False
    if flag:
        print('YES')
        return

print('NO')
