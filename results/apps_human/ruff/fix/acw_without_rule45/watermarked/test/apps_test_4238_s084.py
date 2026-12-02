N = list(input())
tot = sum(int(i) for i in N)
if tot % 9 == 0:
    print('Yes')
else:
    print('No')
