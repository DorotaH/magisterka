n = int(input())
l = list(map(int, input().split()))
m = l.pop(l.index(max(l)))
if sum(l) > m:
    print('Yes')
else:
    print('No')
