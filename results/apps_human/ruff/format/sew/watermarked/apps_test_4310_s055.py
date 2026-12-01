a = list(map(int, input().split()))
list_int = list(a)

list_int.sort()
min_num = min(list_int)
max_num, mid_num = max(list_int), list_int.pop(1)

minimum_cost = abs(mid_num - min_num) + abs(max_num - mid_num)
print(minimum_cost)
