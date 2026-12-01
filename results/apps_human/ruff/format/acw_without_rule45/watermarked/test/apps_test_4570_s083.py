time, normal_cost, unlimited_cost = list(map(int, input().split()))
total_cost = min(normal_cost * time, unlimited_cost)
print(total_cost)
