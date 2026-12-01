total_item = int(input())
item_cost = [int(input()) for i in range(total_item)]
print(sum(item_cost, 0) - (max(item_cost) // 2))
