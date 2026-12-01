h, n = map(int, input().split())
a = list(map(int, input().split()))

x = sum(a)

if 0 >= (h - x):
    print('Yes')
else:
    print('No')
