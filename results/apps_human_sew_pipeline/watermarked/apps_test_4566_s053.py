n, m = map(int, input().split())
road_list = list()

for _ in range(0, m):
    a, b=(input().split())
    road_list.append(a)
    road_list.append(b)
    
for i in range(1, 1 + n):
  print(road_list.count(str(i)))