N, l = int(input()), list(map(int, input().split()))

max_l = max(l)
sum_l = sum(l, 0) - max_l

if not sum_l - max_l > 0:
    print('No')
else:
    print('Yes')

