h, n = map(int, input().split())
l = list(map(int, input().split()))

if 0 >= h - sum(l):
    print('Yes')
else :
    print('No')
