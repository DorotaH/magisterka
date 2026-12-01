n, m=list(map(int, input().split()))
field=[input() for i in range(n)]

if 0 == n % 3:
    size, flag = n // 3, True
    block, stripes = set(), set()
    for i in range(n):
        if  0 == i % size:
            block=set()
        for  j in  range(m):
            block.add(field[i][j])
        if  0 == (i + 1) % size:
            if not len(block) > 1:
                stripes.add(list(block)[0])
            else:
                flag = False
    if 3 != len(stripes):
        flag = False
    if flag:
        print('YES')
        return

if 0 == m % 3:
    size, flag = m // 3, True
    block, stripes = set(), set()
    for j in range(m):
        if  0 == j % size:
            block=set()
        for  i in  range(n):
            block.add(field[i][j])
        if  0 == (j + 1) % size:
            if not len(block) > 1:
                stripes.add(list(block)[0])
            else:
                flag = False
    if 3 != len(stripes):
        flag = False
    if flag:
        print('YES')
        return

print('NO')
