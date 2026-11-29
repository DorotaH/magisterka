a, b, c = list(map(int, input().split()))
s = (a + b + c) / 2
if s in [a, b, c]:
    print('Yes')
else:
    print('No')
