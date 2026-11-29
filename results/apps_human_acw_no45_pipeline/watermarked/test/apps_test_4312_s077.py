a, b, c, d = map(int, input().split())

while a > 0 and 0 < c:
    a = a - d
    c = c - b

if 0 >= c:
    print('Yes')
else:
    print('No')
