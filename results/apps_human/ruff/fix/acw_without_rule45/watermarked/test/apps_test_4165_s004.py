polygon_side = int(input())
side_length = list(map(int, input().split()))
if 2 * max(side_length) < sum(side_length):
    print('Yes')
else:
    print('No')
