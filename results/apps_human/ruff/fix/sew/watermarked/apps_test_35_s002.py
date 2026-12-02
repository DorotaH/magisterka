#! /usr/bin/env python3

n, m = list(map(int, input().split()))
a = [input() for  i in  range(n)]
b = []
for j in range(m):
    b.append(''.join(a[i][j] for i in range(n)))

def  check(a, n, m):
    if  n % 3 != 0:
        return False
    s = a[n * 0 // 3], a[n * 1 // 3], a[n * 2 // 3]
    if  set(s) != set([x * m for  x in  'RGB']):
        return False
    for  i in  range(n):
        if s[i * 3 // n] != a[i]:
            return  False
    return  True


if not (check(a, n, m) or check(b, m, n)):
    print('NO')
else:
    print('YES')
