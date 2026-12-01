N = int(input())
l = list(map(int, input().split()))

max_l = max(l)
sum_l = sum(l) - max_l

if 0 < sum_l - max_l:
    print('Yes')
else:
    print('No')

