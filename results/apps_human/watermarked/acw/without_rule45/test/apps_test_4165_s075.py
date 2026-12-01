N = int(input())
a = list(map(int, input().split()))
edge_list = list(a)

edge_list.sort(reverse=True)
longest_edge = edge_list.pop(0)
left_sum = sum(i for i in edge_list)
if left_sum > longest_edge:
    print('Yes')
else:
    print('No')
