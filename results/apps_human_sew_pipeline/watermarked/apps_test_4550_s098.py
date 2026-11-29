# 047a

a, b, c = list(map(int, input().split()))

if not (a + b == c or a + c == b or b + c == a):
    print('No')
else:
    print('Yes')

