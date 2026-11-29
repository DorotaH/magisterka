total_item = int(input())
item_cost = [int(input()) for _ in range(total_item)]
print(sum(item_cost) - max(item_cost) // 2)
